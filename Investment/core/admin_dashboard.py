# core/admin_dashboard.py
from django.urls import path
from django.contrib import admin
from django.template.response import TemplateResponse
from django.utils.translation import gettext_lazy as _
from django.db.models import Sum
from .models import Project, Unit, Sale

class AdminDashboardView(admin.ModelAdmin):
    change_list_template = "admin/dashboard.html"

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path("dashboard/", self.admin_site.admin_view(self.dashboard_view), name="core_admin_dashboard"),
        ]
        return custom_urls + urls

    def dashboard_view(self, request):
        # Gather KPIs
        projects = Project.objects.all()
        data = []
        total_units = 0
        total_sold = 0
        total_revenue = 0

        for p in projects:
            units_total = p.units.count()
            units_sold = p.units.filter(status="sold").count()
            revenue = Sale.objects.filter(unit__project=p).aggregate(Sum("sale_price"))["sale_price__sum"] or 0
            total_units += units_total
            total_sold += units_sold
            total_revenue += revenue

            data.append({
                "name": p.name,
                "slug": p.slug,
                "total_units": units_total,
                "sold_units": units_sold,
                "revenue": revenue,
                "available": units_total - units_sold,
            })

        context = dict(
            self.admin_site.each_context(request),
            title=_("Real Estate Dashboard"),
            projects=data,
            total_units=total_units,
            total_sold=total_sold,
            total_revenue=total_revenue,
        )
        return TemplateResponse(request, "admin/dashboard.html", context)
