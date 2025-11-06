from rest_framework import serializers
from .models import (
    DocumentCategory, Project, Phase, UnitType, Unit, Lead, Reservation, Sale,
    Investor, Investment, Distribution, Document, MetricSnapshot
)


class PhaseSerializer(serializers.ModelSerializer):
    project_name = serializers.SerializerMethodField()

    class Meta:
        model = Phase
        fields = [
            "id", "project", "project_name", "name", "sequence",
            "units_in_phase", "start_date", "completion_date"
        ]

    def get_project_name(self, obj):
        return obj.project.name if obj.project else None


class UnitTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = UnitType
        fields = "__all__"


class UnitSerializer(serializers.ModelSerializer):
    unit_type = UnitTypeSerializer(read_only=True)
    unit_type_id = serializers.PrimaryKeyRelatedField(queryset=UnitType.objects.all(), source="unit_type", write_only=True)

    class Meta:
        model = Unit
        fields = [
            "id", "project", "phase", "unit_number", "unit_type", "unit_type_id",
            "sq_ft", "price", "status", "floor_plan", "created_at"
        ]
        read_only_fields = ("created_at",)


class ProjectSerializer(serializers.ModelSerializer):
    phases = PhaseSerializer(many=True, read_only=True)
    units = UnitSerializer(many=True, read_only=True)

    class Meta:
        model = Project
        fields = "__all__"


class LeadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lead
        fields = "__all__"
        read_only_fields = ("created_at",)


class ReservationSerializer(serializers.ModelSerializer):
    lead = LeadSerializer(read_only=True)
    lead_id = serializers.PrimaryKeyRelatedField(queryset=Lead.objects.all(), source="lead", write_only=True)

    class Meta:
        model = Reservation
        fields = [
            "id", "lead", "lead_id", "unit", "deposit_amount",
            "reserved_on", "expires_on", "status", "refundable", "notes"
        ]
        read_only_fields = ("reserved_on",)


class SaleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sale
        fields = "__all__"


class InvestorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Investor
        fields = "__all__"
    def get_user_name(self, obj):
        return obj.user.get_full_name() or obj.user.username if obj.user else None



class InvestmentSerializer(serializers.ModelSerializer):
    investor_name = serializers.SerializerMethodField()
    project_name = serializers.SerializerMethodField()

    class Meta:
        model = Investment
        fields = [
            "id",
            "investor",
            "project",
            "amount",
            "committed_on",
            "investor_name",
            "project_name",
        ]

    def get_investor_name(self, obj):
        return obj.investor.entity_name if obj.investor else None

    def get_project_name(self, obj):
        return obj.project.name if obj.project else None

class DistributionSerializer(serializers.ModelSerializer):
    investor_name = serializers.SerializerMethodField()

    class Meta:
        model = Distribution
        fields = [
            "id", "investment", "amount", "distributed_on", "note", "investor_name"
        ]

    def get_investor_name(self, obj):
        return obj.investment.investor.entity_name if obj.investment and obj.investment.investor else None
    


class DocumentCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = DocumentCategory
        fields = "__all__"


class DocumentSerializer(serializers.ModelSerializer):
    project_name = serializers.SerializerMethodField()
    investor_name = serializers.SerializerMethodField()
    category_name = serializers.SerializerMethodField()
    visibility_display = serializers.SerializerMethodField()
    file_url = serializers.SerializerMethodField()

    class Meta:
        model = Document
        fields = [
            "id",
            "title",
            "project",
            "investor",
            "category",
            "visibility",
            "project_name",
            "investor_name",
            "category_name",
            "visibility_display",
            "file_url",
        ]

    def get_project_name(self, obj):
        return obj.project.name if obj.project else None

    def get_investor_name(self, obj):
        return obj.investor.entity_name if obj.investor else None

    def get_category_name(self, obj):
        return obj.category.name if obj.category else None

    def get_visibility_display(self, obj):
        return obj.get_visibility_display() if hasattr(obj, "get_visibility_display") else obj.visibility

    def get_file_url(self, obj):
        request = self.context.get("request")
        if obj.file and request:
            return request.build_absolute_uri(obj.file.url)
        return obj.file.url if obj.file else None

class MetricSnapshotSerializer(serializers.ModelSerializer):
    project_name = serializers.SerializerMethodField()

    class Meta:
        model = MetricSnapshot
        fields = [
            "id", "project", "project_name", "date", "units_sold", "revenue"
        ]

    def get_project_name(self, obj):
        return obj.project.name if obj.project else None
