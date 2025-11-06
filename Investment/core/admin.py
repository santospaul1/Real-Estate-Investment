from django.utils.html import format_html
from django.db.models import Sum
from .custom_admin import custom_admin_site
from .models import (
    DocumentCategory, Project, Phase, UnitType, Unit, Lead, Reservation,
    Sale, Investor, Investment, Distribution, Document, MetricSnapshot
)
from django.contrib import messages
from django.urls import path
from django.shortcuts import redirect
# ----------------------
# INLINE CONFIGURATIONS
# ----------------------

from django.contrib import admin


class PhaseInline(admin.TabularInline):
    model = Phase
    extra = 0
    fields = ("name", "sequence", "units_in_phase", "start_date", "completion_date")


class UnitInline(admin.TabularInline):
    model = Unit
    extra = 0
    fields = ("unit_number", "unit_type", "sq_ft", "price", "status")
    readonly_fields = ("status",)


class ReservationInline(admin.TabularInline):
    model = Reservation
    extra = 0
    fields = ("lead", "deposit_amount", "reserved_on", "status")
    readonly_fields = ("reserved_on",)


class InvestmentInline(admin.TabularInline):
    model = Investment
    extra = 0
    fields = ("project", "amount", "tranche", "committed_on", "disbursed_on")
    readonly_fields = ("committed_on",)


# ----------------------
# MAIN ADMIN CLASSES
# ----------------------

class ProjectAdmin(admin.ModelAdmin):
    list_display = (
        "name", "slug", "total_units", "total_commercial",
        "start_date", "expected_completion", "units_sold_display",
        "revenue_display",
    )
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name", "slug", "address")
    list_filter = ("start_date", "expected_completion")
    inlines = [PhaseInline]

    @admin.display(description="Units Sold")
    def units_sold_display(self, obj):
        return obj.units.filter(status="sold").count()

    @admin.display(description="Revenue", ordering="units__sale__sale_price")
    def revenue_display(self, obj):
        total = (
            Sale.objects.filter(unit__project=obj)
            .aggregate(Sum("sale_price"))["sale_price__sum"]
        )
        return f"${total:,.0f}" if total else "—"


class PhaseAdmin(admin.ModelAdmin):
    list_display = ("project", "name", "sequence", "units_in_phase", "start_date", "completion_date")
    list_filter = ("project",)
    search_fields = ("name", "project__name")


class UnitTypeAdmin(admin.ModelAdmin):
    list_display = ("name", "min_sqft", "max_sqft")
    search_fields = ("name",)


@admin.register(Unit)
class UnitAdmin(admin.ModelAdmin):
    list_display = (
        "unit_number", "project", "phase", "unit_type",
        "sq_ft", "price", "status", "floor_plan_link", "quick_actions"
    )
    list_filter = ("status", "project", "unit_type")
    search_fields = ("unit_number", "project__name")
    list_editable = ("status",)
    readonly_fields = ("created_at",)

    @admin.display(description="Actions")
    def quick_actions(self, obj):
        if obj.status == "available":
            return format_html(
                '<a class="button" href="{}">Reserve</a> &nbsp;'
                '<a class="button" href="{}">Sell</a>',
                f"/admin/core/unit/{obj.id}/reserve_action/",
                f"/admin/core/unit/{obj.id}/sell_action/"
            )
        elif obj.status == "reserved":
            return format_html('<span class="text-warning">Reserved</span>')
        elif obj.status == "sold":
            return format_html('<span class="text-success">Sold</span>')
        return "-"
    
    @admin.display(description="Floor Plan")
    def floor_plan_link(self, obj):
        if getattr(obj, "floor_plan", None):
            return format_html('<a href="{}" target="_blank">View</a>', obj.floor_plan.url)
        return "—"


    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path(
                "<int:unit_id>/reserve_action/",
                self.admin_site.admin_view(self.reserve_action),
                name="unit_reserve_action",
            ),
            path(
                "<int:unit_id>/sell_action/",
                self.admin_site.admin_view(self.sell_action),
                name="unit_sell_action",
            ),
        ]
        return custom_urls + urls

    def reserve_action(self, request, unit_id):
        from .models import Unit, Reservation, Lead
        unit = Unit.objects.get(pk=unit_id)
        lead = Lead.objects.first()
        if not lead:
            self.message_user(request, "No leads found to reserve this unit.", level="error")
            return redirect("admin:core_unit_changelist")

        Reservation.objects.create(
            lead=lead, unit=unit, deposit_amount=10000, expires_on="2025-12-31T00:00:00Z"
        )
        unit.status = Unit.STATUS_RESERVED
        unit.save()
        self.message_user(request, f"Unit {unit.unit_number} reserved for {lead.first_name}.", level="success")
        return redirect("admin:core_unit_changelist")

    def sell_action(self, request, unit_id):
        from .models import Unit, Sale, Lead
        unit = Unit.objects.get(pk=unit_id)
        lead = Lead.objects.first()
        if not lead:
            self.message_user(request, "No buyer found in leads list.", level="error")
            return redirect("admin:core_unit_changelist")

        Sale.objects.create(unit=unit, buyer=lead, sale_price=unit.price)
        unit.status = Unit.STATUS_SOLD
        unit.save()
        self.message_user(request, f"Unit {unit.unit_number} marked as sold to {lead.first_name}.", level="success")
        return redirect("admin:core_unit_changelist")


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "email", "phone", "source", "created_at")
    search_fields = ("first_name", "last_name", "email", "phone")
    list_filter = ("source",)
    readonly_fields = ("created_at",)

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path(
                "<int:lead_id>/convert/",
                self.admin_site.admin_view(self.convert_to_reservation),
                name="lead_convert_reservation",
            ),
        ]
        return custom_urls + urls

    def convert_to_reservation(self, request, lead_id):
        from .models import Lead, Unit, Reservation
        lead = Lead.objects.get(pk=lead_id)
        available_units = Unit.objects.filter(status="available").first()
        if not available_units:
            messages.error(request, "No available units to assign.")
            return redirect("admin:core_lead_changelist")

        Reservation.objects.create(
            lead=lead,
            unit=available_units,
            deposit_amount=10000,
            expires_on="2025-12-31T00:00:00Z",
        )
        available_units.status = "reserved"
        available_units.save()
        messages.success(request, f"Lead {lead} converted to Reservation successfully.")
        return redirect("admin:core_reservation_changelist")

class ReservationAdmin(admin.ModelAdmin):
    list_display = (
        "id", "lead", "unit", "deposit_amount", "reserved_on",
        "expires_on", "status", "refundable"
    )
    list_filter = ("status", "refundable")
    search_fields = ("lead__first_name", "lead__email", "unit__unit_number")
    readonly_fields = ("reserved_on",)
    autocomplete_fields = ("lead", "unit")


class SaleAdmin(admin.ModelAdmin):
    list_display = ("unit", "buyer", "sale_price", "contract_signed_on", "closing_date", "payment_status")
    search_fields = ("unit__unit_number", "buyer__first_name", "buyer__email")
    list_filter = ("payment_status",)
    readonly_fields = ("contract_signed_on", "closing_date")


@admin.register(Investor)
class InvestorAdmin(admin.ModelAdmin):
    list_display = (
        "user", "entity_name", "contact_email",
        "committed_amount_display", "total_distributions_display",
        "roi_display", "investment_count", "report_link"  # ✅ include here
    )
    search_fields = ("user__username", "entity_name", "contact_email")
    inlines = [InvestmentInline]

    @admin.display(description="Committed")
    def committed_amount_display(self, obj):
        return f"${obj.investments.aggregate(Sum('amount'))['amount__sum'] or 0:,.0f}"

    @admin.display(description="Distributions")
    def total_distributions_display(self, obj):
        total = Distribution.objects.filter(investment__investor=obj).aggregate(Sum("amount"))["amount__sum"] or 0
        return f"${total:,.0f}"

    @admin.display(description="ROI (%)")
    def roi_display(self, obj):
        invested = obj.investments.aggregate(Sum("amount"))["amount__sum"] or 0
        distributed = Distribution.objects.filter(investment__investor=obj).aggregate(Sum("amount"))["amount__sum"] or 0
        if invested == 0:
            return "—"
        roi = (distributed / invested) * 100
        return f"{roi:.1f}%"

    @admin.display(description="Investments")
    def investment_count(self, obj):
        return obj.investments.count()

    @admin.display(description="Report")
    def report_link(self, obj):  # ✅ moved here
        from django.urls import reverse
        from django.utils.html import format_html
        url = reverse("investor_report_pdf", args=[obj.id])
        return format_html('<a class="button" href="{}" target="_blank">Download PDF</a>', url)


class InvestmentAdmin(admin.ModelAdmin):
    list_display = ("investor", "project", "amount", "tranche", "committed_on", "disbursed_on")
    list_filter = ("project",)
    search_fields = ("investor__entity_name", "project__name")
    readonly_fields = ("committed_on",)


class DistributionAdmin(admin.ModelAdmin):
    list_display = ("investment", "amount", "distributed_on", "note")
    list_filter = ("distributed_on", "investment__project")
    search_fields = ("investment__investor__entity_name", "note")

@admin.register(DocumentCategory)
class DocumentCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "description")
    search_fields = ("name",)


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "project", "investor", "visibility", "file_link", "uploaded_at")
    list_filter = ("category", "visibility", "project")
    search_fields = ("title", "project__name", "investor__entity_name")

    @admin.display(description="File")
    def file_link(self, obj):
        if obj.file:
            return format_html('<a href="{}" target="_blank">Download</a>', obj.file.url)
        return "—"


class MetricSnapshotAdmin(admin.ModelAdmin):
    list_display = ("project", "date", "units_sold", "revenue", "irr", "cash_multiple")
    list_filter = ("project", "date")
    ordering = ("-date",)
    search_fields = ("project__name",)

from django.urls import reverse

@admin.display(description="Report")
def report_link(self, obj):
    url = reverse("investor_report_pdf", args=[obj.id])
    return format_html('<a class="button" href="{}" target="_blank">Download PDF</a>', url)

InvestorAdmin.list_display += ("report_link",)
# ----------------------
# REGISTER WITH CUSTOM ADMIN SITE
# ----------------------

custom_admin_site.register(Project, ProjectAdmin)
custom_admin_site.register(Phase, PhaseAdmin)
custom_admin_site.register(UnitType, UnitTypeAdmin)
custom_admin_site.register(Unit, UnitAdmin)
custom_admin_site.register(Lead, LeadAdmin)
custom_admin_site.register(Reservation, ReservationAdmin)
custom_admin_site.register(Sale, SaleAdmin)
custom_admin_site.register(Investor, InvestorAdmin)
custom_admin_site.register(Investment, InvestmentAdmin)
custom_admin_site.register(Distribution, DistributionAdmin)
custom_admin_site.register(Document, DocumentAdmin)
custom_admin_site.register(MetricSnapshot, MetricSnapshotAdmin)
