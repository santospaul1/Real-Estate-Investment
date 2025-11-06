from django.conf import settings
from django.db import models
from django.utils import timezone


class Project(models.Model):
    """Represents a real estate development project (e.g., PropelVista)."""
    name = models.CharField(max_length=255, default="PropelVista")
    slug = models.SlugField(max_length=255, unique=True)
    description = models.TextField(blank=True)
    address = models.TextField(blank=True)
    total_units = models.PositiveIntegerField(default=0)
    total_commercial = models.PositiveIntegerField(default=0)
    start_date = models.DateField(null=True, blank=True)
    expected_completion = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Phase(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="phases")
    name = models.CharField(max_length=120)
    sequence = models.PositiveSmallIntegerField(default=1)
    units_in_phase = models.PositiveIntegerField(default=0)
    start_date = models.DateField(null=True, blank=True)
    completion_date = models.DateField(null=True, blank=True)

    class Meta:
        ordering = ("project", "sequence")

    def __str__(self):
        return f"{self.project.name} - {self.name}"


class UnitType(models.Model):
    """Examples: Studio, 1BR, 2BR, 3BR, Commercial"""
    name = models.CharField(max_length=80)
    min_sqft = models.PositiveIntegerField(null=True, blank=True)
    max_sqft = models.PositiveIntegerField(null=True, blank=True)

    def __str__(self):
        return self.name


class Unit(models.Model):
    STATUS_AVAILABLE = "available"
    STATUS_RESERVED = "reserved"
    STATUS_SOLD = "sold"
    STATUS_HOLD = "hold"

    STATUS_CHOICES = [
        (STATUS_AVAILABLE, "Available"),
        (STATUS_RESERVED, "Reserved"),
        (STATUS_SOLD, "Sold"),
        (STATUS_HOLD, "Hold"),
    ]

    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="units")
    phase = models.ForeignKey(Phase, on_delete=models.SET_NULL, null=True, blank=True, related_name="units")
    unit_number = models.CharField(max_length=50)
    unit_type = models.ForeignKey(UnitType, on_delete=models.PROTECT, related_name="units")
    sq_ft = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=14, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_AVAILABLE)
    floor_plan = models.FileField(upload_to="floorplans/", null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("project", "unit_number")
        ordering = ("project", "unit_number")

    def __str__(self):
        return f"{self.project.slug}-{self.unit_number}"


class Lead(models.Model):
    """Prospective buyer / tenant / broker lead"""
    first_name = models.CharField(max_length=120)
    last_name = models.CharField(max_length=120, blank=True)
    email = models.EmailField()
    phone = models.CharField(max_length=50, blank=True)
    source = models.CharField(max_length=120, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} <{self.email}>"


class Reservation(models.Model):
    STATUS_ACTIVE = "active"
    STATUS_CANCELLED = "cancelled"
    STATUS_CONVERTED = "converted"
    STATUS_EXPIRED = "expired"

    STATUS_CHOICES = [
        (STATUS_ACTIVE, "Active"),
        (STATUS_CANCELLED, "Cancelled"),
        (STATUS_CONVERTED, "Converted"),
        (STATUS_EXPIRED, "Expired"),
    ]

    lead = models.ForeignKey(Lead, on_delete=models.CASCADE, related_name="reservations")
    unit = models.ForeignKey(Unit, on_delete=models.CASCADE, related_name="reservations")
    deposit_amount = models.DecimalField(max_digits=12, decimal_places=2)
    reserved_on = models.DateTimeField(auto_now_add=True)
    expires_on = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_ACTIVE)
    refundable = models.BooleanField(default=True)
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ("-reserved_on",)

    def __str__(self):
        return f"Reservation {self.id} - {self.unit} ({self.status})"


class Sale(models.Model):
    unit = models.OneToOneField(Unit, on_delete=models.CASCADE, related_name="sale")
    buyer = models.ForeignKey(Lead, on_delete=models.SET_NULL, null=True, related_name="purchases")
    contract_signed_on = models.DateField(null=True, blank=True)
    closing_date = models.DateField(null=True, blank=True)
    sale_price = models.DecimalField(max_digits=14, decimal_places=2)
    payment_status = models.CharField(max_length=50, default="pending")

    def __str__(self):
        return f"Sale {self.unit} - {self.sale_price}"


class Investor(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="investor_profile")
    entity_name = models.CharField(max_length=200, blank=True)
    contact_email = models.EmailField()
    committed_amount = models.DecimalField(max_digits=16, decimal_places=2, default=0)
    preferred_return_pct = models.DecimalField(max_digits=5, decimal_places=2, default=12.00)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.entity_name or str(self.user)


class Investment(models.Model):
    investor = models.ForeignKey(Investor, on_delete=models.CASCADE, related_name="investments")
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="investments")
    amount = models.DecimalField(max_digits=16, decimal_places=2)
    tranche = models.CharField(max_length=100, blank=True)
    committed_on = models.DateTimeField(auto_now_add=True)
    disbursed_on = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.investor} -> {self.project} ${self.amount}"


class Distribution(models.Model):
    investment = models.ForeignKey(Investment, on_delete=models.CASCADE, related_name="distributions")
    amount = models.DecimalField(max_digits=16, decimal_places=2)
    distributed_on = models.DateField(default=timezone.now)
    note = models.TextField(blank=True)

    def __str__(self):
        return f"Distribution {self.investment} {self.amount}"


class DocumentCategory(models.Model):
    """Category or folder for grouping documents."""
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Document(models.Model):
    """Project / Investor / General document repository."""
    DOC_VISIBILITY = [
        ("public", "Public"),
        ("private", "Private"),
        ("investor", "Investor Only"),
    ]

    project = models.ForeignKey(
        Project, on_delete=models.CASCADE, related_name="documents", null=True, blank=True
    )
    investor = models.ForeignKey(
        "Investor", on_delete=models.CASCADE, related_name="documents", null=True, blank=True
    )
    category = models.ForeignKey(
        DocumentCategory, on_delete=models.SET_NULL, null=True, blank=True, related_name="documents"
    )
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    file = models.FileField(upload_to="documents/")
    doc_type = models.CharField(max_length=100, blank=True)
    visibility = models.CharField(max_length=20, choices=DOC_VISIBILITY, default="private")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-uploaded_at"]

    def __str__(self):
        return self.title


class MetricSnapshot(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="metrics")
    date = models.DateField()
    units_sold = models.PositiveIntegerField(default=0)
    revenue = models.DecimalField(max_digits=16, decimal_places=2, default=0)
    cash_multiple = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True)
    irr = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True)

    class Meta:
        ordering = ("-date",)

    def __str__(self):
        return f"{self.project.slug} - {self.date}"
