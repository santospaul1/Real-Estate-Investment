from django.contrib import admin
from django.urls import path
from django.template.response import TemplateResponse
from django.db.models import Sum
from django.utils.translation import gettext_lazy as _

class CustomAdminSite(admin.AdminSite):
    site_header = "PropelVista Administration"
    site_title = "PropelVista Admin"
    index_title = "Welcome to the Real Estate Dashboard"

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path("dashboard/", self.admin_view(self.dashboard_view), name="admin_dashboard"),
        ]
        return custom_urls + urls

    def dashboard_view(self, request):
        from .models import Project, Sale  # Lazy import

        projects = Project.objects.all()
        total_units = 0
        total_sold = 0
        total_revenue = 0
        data = []

        for p in projects:
            units_total = p.units.count()
            units_sold = p.units.filter(status="sold").count()
            revenue = (
                Sale.objects.filter(unit__project=p)
                .aggregate(Sum("sale_price"))["sale_price__sum"] or 0
            )
            total_units += units_total
            total_sold += units_sold
            total_revenue += revenue

            data.append({
                "name": p.name,
                "slug": p.slug,
                "total_units": units_total,
                "sold_units": units_sold,
                "available": units_total - units_sold,
                "revenue": revenue,
            })

        context = dict(
            self.each_context(request),
            title=_("Admin Dashboard"),
            projects=data,
            total_units=total_units,
            total_sold=total_sold,
            total_revenue=total_revenue,
        )
        return TemplateResponse(request, "admin/global_dashboard.html", context)


custom_admin_site = CustomAdminSite(name="custom_admin")
