from django.db import models
from apps.common.models import BaseModel
from apps.restaurants.models import Restaurant

class Branch(BaseModel):
    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.CASCADE,
        related_name="branches"
    )

    manager = models.OneToOneField(
        "employees.Employee",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="managed_branch"
    )

    branch_code = models.CharField(max_length=20, unique=True)

    name = models.CharField(max_length=100)

    email = models.EmailField(blank=True, null=True)

    phone = models.CharField(max_length=20)

    whatsapp = models.CharField(max_length=20, blank=True, null=True)

    landline = models.CharField(max_length=20, blank=True, null=True)

    address = models.TextField()

    latitude = models.DecimalField(max_digits=10, decimal_places=8)

    longitude = models.DecimalField(max_digits=11, decimal_places=8)

    delivery_radius_km = models.DecimalField(max_digits=5, decimal_places=2)

    delivery_fee = models.DecimalField(max_digits=10, decimal_places=2)

    minimum_order = models.DecimalField(max_digits=10, decimal_places=2)

    estimated_preparation_minutes = models.IntegerField()

    estimated_delivery_minutes = models.IntegerField()

    pickup_enabled = models.BooleanField(default=True)

    delivery_enabled = models.BooleanField(default=True)

    class Meta:
        db_table = "branches"
        constraints = [
            models.UniqueConstraint(
                fields=["restaurant", "name"],
                name="unique_branch_name_per_restaurant",
            )
        ]

    def __str__(self):
        return f"{self.restaurant.name} - {self.name}"

class BranchHours(BaseModel):
    class Weekday(models.IntegerChoices):
        MONDAY = 0, "Monday"
        TUESDAY = 1, "Tuesday"
        WEDNESDAY = 2, "Wednesday"
        THURSDAY = 3, "Thursday"
        FRIDAY = 4, "Friday"
        SATURDAY = 5, "Saturday"
        SUNDAY = 6, "Sunday"

    branch = models.ForeignKey(
        Branch,
        on_delete=models.CASCADE,
        related_name="opening_hours"
    )

    weekday = models.IntegerField(choices=Weekday.choices)

    opening_time = models.TimeField(null=True, blank=True)

    closing_time = models.TimeField(null=True, blank=True)

    is_closed = models.BooleanField(default=False)

    class Meta:
        db_table = "branch_hours"
        unique_together = ("branch", "weekday")