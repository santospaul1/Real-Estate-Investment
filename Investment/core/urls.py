from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework.routers import DefaultRouter
from .views import (
    DocumentCategoryViewSet, ProjectViewSet, PhaseViewSet, UnitTypeViewSet, UnitViewSet, LeadViewSet,
    ReservationViewSet, SaleViewSet, InvestorViewSet, InvestmentViewSet,
    DistributionViewSet, DocumentViewSet, MetricSnapshotViewSet, kpi_data
)
from core.views_dashboard import document_center, investor_dashboard, kpi_dashboard
from core.views_pdf import investor_report_pdf

router = DefaultRouter()
router.register(r"projects", ProjectViewSet, basename="project")
router.register(r"phases", PhaseViewSet, basename="phase")
router.register(r"unit-types", UnitTypeViewSet, basename="unittype")
router.register(r"units", UnitViewSet, basename="unit")
router.register(r"leads", LeadViewSet, basename="lead")
router.register(r"reservations", ReservationViewSet, basename="reservation")
router.register(r"sales", SaleViewSet, basename="sale")
router.register(r"investors", InvestorViewSet, basename="investor")
router.register(r"investments", InvestmentViewSet, basename="investment")
router.register(r"distributions", DistributionViewSet, basename="distribution")
router.register(r"documents", DocumentViewSet)
router.register(r"document-categories", DocumentCategoryViewSet)
router.register(r"metrics", MetricSnapshotViewSet, basename="metric")


urlpatterns = [
    path("", include(router.urls)),
    # KPI endpoints
    path("kpis/", kpi_data, name="kpi_summary"),
    path("kpis/<slug:project_slug>/", kpi_data, name="kpi_summary_project"),
    path('investors/', investor_dashboard, name='investor_dashboard'),
    path('documents/center/', document_center, name='document_center'),
    path("kpi-dashboard/", kpi_dashboard, name="kpi_dashboard"),
    path("investor-report/<int:investor_id>/", investor_report_pdf, name="investor_report_pdf"),
]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)