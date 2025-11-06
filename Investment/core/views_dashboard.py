from django.shortcuts import render
from django.db.models import Sum
from django.db.models import Sum, Count, F, FloatField
from django.db.models.functions import Coalesce
from .models import Document, Investment, Investor, Distribution, Project, Sale, Unit
from django.utils import timezone

def investor_dashboard(request):
    investors = Investor.objects.prefetch_related("investments")
    summary = []

    for inv in investors:
        invested = inv.investments.aggregate(Sum("amount"))["amount__sum"] or 0
        distributed = Distribution.objects.filter(investment__investor=inv).aggregate(Sum("amount"))["amount__sum"] or 0
        roi = (distributed / invested * 100) if invested > 0 else 0

        summary.append({
            "investor": inv.entity_name or inv.user.username,
            "invested": invested,
            "distributed": distributed,
            "roi": round(roi, 2),
        })

    total_invested = sum(i["invested"] for i in summary)
    total_distributed = sum(i["distributed"] for i in summary)

    return render(request, "admin/investor_dashboard.html", {
        "summary": summary,
        "total_invested": total_invested,
        "total_distributed": total_distributed,
        "total_roi": round((total_distributed / total_invested * 100) if total_invested > 0 else 0, 2),
    })

def document_center(request):
    documents = Document.objects.select_related("project", "category", "investor").all()
    return render(request, "admin/document_center.html", {"documents": documents})


def kpi_dashboard(request):
    """Render KPI dashboard with aggregated metrics and charts."""
    today = timezone.now().date()

    # --- PROJECT METRICS ---
    total_projects = Project.objects.count()
    total_units = Unit.objects.count()
    units_sold = Unit.objects.filter(status="sold").count()
    total_revenue = Sale.objects.aggregate(
        total=Coalesce(Sum("sale_price"), 0, output_field=FloatField())
    )["total"]
    sold_percentage = (units_sold / total_units * 100) if total_units else 0

    # --- INVESTMENT METRICS ---
    total_investors = Investment.objects.values("investor").distinct().count()
    total_invested = Investment.objects.aggregate(
        total=Coalesce(Sum("amount"), 0, output_field=FloatField())
    )["total"]
    total_distributed = Distribution.objects.aggregate(
        total=Coalesce(Sum("amount"), 0, output_field=FloatField())
    )["total"]

    # --- PROJECT REVENUE CHART DATA ---
    project_revenue = (
        Project.objects.annotate(
            revenue=Coalesce(Sum("units__sale__sale_price"), 0, output_field=FloatField())
        )
        .values("name", "revenue")
        .order_by("-revenue")
    )

    # --- INVESTOR DISTRIBUTION CHART ---
    investor_dist = (
        Investment.objects.values("investor__entity_name")
        .annotate(total=Sum("amount"))
        .order_by("-total")[:5]
    )

    context = {
        "total_projects": total_projects,
        "total_units": total_units,
        "units_sold": units_sold,
        "sold_percentage": round(sold_percentage, 1),
        "total_revenue": total_revenue,
        "total_investors": total_investors,
        "total_invested": total_invested,
        "total_distributed": total_distributed,
        "project_revenue": list(project_revenue),
        "investor_dist": list(investor_dist),
        "today": today,
    }

    return render(request, "admin/kpi_dashboard.html", context)