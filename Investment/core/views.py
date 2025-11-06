from decimal import Decimal
from django.db.models import Count, Sum
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import (
    DocumentCategory, Project, Phase, UnitType, Unit, Lead, Reservation, Sale,
    Investor, Investment, Distribution, Document, MetricSnapshot
)
from .serializers import (
    DocumentCategorySerializer, ProjectSerializer, PhaseSerializer, UnitTypeSerializer, UnitSerializer,
    LeadSerializer, ReservationSerializer, SaleSerializer,
    InvestorSerializer, InvestmentSerializer, DistributionSerializer,
    DocumentSerializer, MetricSnapshotSerializer
)
from django.utils import timezone
from datetime import timedelta


class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class PhaseViewSet(viewsets.ModelViewSet):
    queryset = Phase.objects.all()
    serializer_class = PhaseSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class UnitTypeViewSet(viewsets.ModelViewSet):
    queryset = UnitType.objects.all()
    serializer_class = UnitTypeSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class UnitViewSet(viewsets.ModelViewSet):
    queryset = Unit.objects.select_related("project", "phase", "unit_type").all()
    serializer_class = UnitSerializer

    @action(detail=False, methods=["get"])
    def available(self, request):
        """List available units optionally filtered by project or type."""
        project_id = request.query_params.get("project_id")
        unit_type_id = request.query_params.get("unit_type_id")
        qs = self.queryset.filter(status=Unit.STATUS_AVAILABLE)
        if project_id:
            qs = qs.filter(project_id=project_id)
        if unit_type_id:
            qs = qs.filter(unit_type_id=unit_type_id)
        serializer = self.get_serializer(qs, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=["post"])
    def reserve(self, request, pk=None):
        """Reserve a specific unit."""
        unit = self.get_object()
        if unit.status != Unit.STATUS_AVAILABLE:
            return Response({"error": "Unit not available"}, status=status.HTTP_400_BAD_REQUEST)

        lead_id = request.data.get("lead_id")
        deposit = request.data.get("deposit_amount", 0)
        expires_on = request.data.get("expires_on")

        from .models import Lead, Reservation
        try:
            lead = Lead.objects.get(pk=lead_id)
        except Lead.DoesNotExist:
            return Response({"error": "Invalid lead"}, status=status.HTTP_404_NOT_FOUND)

        reservation = Reservation.objects.create(
            lead=lead,
            unit=unit,
            deposit_amount=deposit,
            expires_on=expires_on,
        )
        unit.status = Unit.STATUS_RESERVED
        unit.save()

        return Response(
            {"message": f"Unit reserved successfully", "reservation_id": reservation.id},
            status=status.HTTP_201_CREATED,
        )

    @action(detail=True, methods=["post"])
    def mark_sold(self, request, pk=None):
        """Mark a unit as sold and create a Sale record."""
        unit = self.get_object()
        if unit.status == Unit.STATUS_SOLD:
            return Response({"error": "Already sold"}, status=status.HTTP_400_BAD_REQUEST)

        buyer_id = request.data.get("buyer_id")
        sale_price = request.data.get("sale_price")

        from .models import Lead, Sale
        try:
            buyer = Lead.objects.get(pk=buyer_id)
        except Lead.DoesNotExist:
            return Response({"error": "Invalid buyer"}, status=status.HTTP_404_NOT_FOUND)

        Sale.objects.create(unit=unit, buyer=buyer, sale_price=sale_price)
        unit.status = Unit.STATUS_SOLD
        unit.save()

        return Response({"message": f"Unit {unit.unit_number} marked as sold"}, status=status.HTTP_200_OK)

class LeadViewSet(viewsets.ModelViewSet):
    queryset = Lead.objects.all().order_by("-created_at")
    serializer_class = LeadSerializer

    @action(detail=True, methods=["post"])
    def convert_to_reservation(self, request, pk=None):
        """Convert a lead into a reservation."""
        lead = self.get_object()
        unit_id = request.data.get("unit_id")
        deposit = request.data.get("deposit_amount", 0)
        expires_on = request.data.get("expires_on")

        if not unit_id:
            return Response({"error": "unit_id is required"}, status=status.HTTP_400_BAD_REQUEST)

        from .models import Unit, Reservation
        try:
            unit = Unit.objects.get(pk=unit_id)
        except Unit.DoesNotExist:
            return Response({"error": "Invalid unit ID"}, status=status.HTTP_404_NOT_FOUND)

        # Create reservation
        reservation = Reservation.objects.create(
            lead=lead,
            unit=unit,
            deposit_amount=deposit,
            expires_on=expires_on,
        )

        # Update unit status
        unit.status = Unit.STATUS_RESERVED
        unit.save()

        return Response(
            {"message": f"Lead converted to reservation {reservation.id}"},
            status=status.HTTP_201_CREATED
        )

class ReservationViewSet(viewsets.ModelViewSet):
    queryset = Reservation.objects.select_related("lead", "unit").all()
    serializer_class = ReservationSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class SaleViewSet(viewsets.ModelViewSet):
    queryset = Sale.objects.select_related("unit", "buyer").all()
    serializer_class = SaleSerializer
    permission_classes = [permissions.IsAuthenticated]


class InvestorViewSet(viewsets.ModelViewSet):
    queryset = Investor.objects.prefetch_related("investments", "investments__project")
    serializer_class = InvestorSerializer

    @action(detail=True, methods=["get"])
    def portfolio(self, request, pk=None):
        """Show total invested, distributed, and active projects for an investor."""
        investor = self.get_object()
        total_invested = investor.investments.aggregate(Sum("amount"))["amount__sum"] or 0
        total_distributed = Distribution.objects.filter(
            investment__investor=investor
        ).aggregate(Sum("amount"))["amount__sum"] or 0

        active_projects = (
            investor.investments.values("project__name", "project__slug")
            .annotate(total=Sum("amount"))
            .order_by("project__name")
        )

        return Response({
            "investor": investor.entity_name or investor.user.username,
            "total_invested": total_invested,
            "total_distributed": total_distributed,
            "active_projects": list(active_projects),
        })


class InvestmentViewSet(viewsets.ModelViewSet):
    queryset = Investment.objects.select_related("investor", "project")
    serializer_class = InvestmentSerializer

    @action(detail=False, methods=["get"])
    def summary(self, request):
        """Returns aggregated investment stats across all investors."""
        total_invested = self.queryset.aggregate(Sum("amount"))["amount__sum"] or 0
        total_investors = Investor.objects.count()
        total_projects = self.queryset.values("project").distinct().count()

        return Response({
            "total_invested": total_invested,
            "total_investors": total_investors,
            "total_projects": total_projects,
        })


class DistributionViewSet(viewsets.ModelViewSet):
    queryset = Distribution.objects.select_related("investment", "investment__investor")
    serializer_class = DistributionSerializer

    @action(detail=False, methods=["get"])
    def recent(self, request):
        """List latest 10 distributions."""
        qs = self.queryset.order_by("-distributed_on")[:10]
        return Response(self.get_serializer(qs, many=True).data)

class DocumentCategoryViewSet(viewsets.ModelViewSet):
    queryset = DocumentCategory.objects.all()
    serializer_class = DocumentCategorySerializer


class DocumentViewSet(viewsets.ModelViewSet):
    queryset = Document.objects.select_related("project", "investor", "category")
    serializer_class = DocumentSerializer

    def get_queryset(self):
        qs = super().get_queryset()
        category = self.request.query_params.get("category")
        project = self.request.query_params.get("project")
        visibility = self.request.query_params.get("visibility")
        if category:
            qs = qs.filter(category_id=category)
        if project:
            qs = qs.filter(project_id=project)
        if visibility:
            qs = qs.filter(visibility=visibility)
        return qs

class MetricSnapshotViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = MetricSnapshot.objects.select_related("project").all()
    serializer_class = MetricSnapshotSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


@api_view(["GET"])
def kpi_data(request):
    from .models import Project, Unit, Sale, Investment, Distribution
    from django.db.models import Sum, FloatField
    from django.db.models.functions import Coalesce

    project_revenue = (
        Project.objects.annotate(
            revenue=Coalesce(Sum("units__sale__sale_price"), 0, output_field=FloatField())
        )
        .values("name", "revenue")
    )
    total_revenue = sum(x["revenue"] for x in project_revenue)
    return Response({"total_revenue": total_revenue, "project_revenue": list(project_revenue)})