from django.db import models
from apps.common.models import BaseModel


class Role(BaseModel):
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True, null=True)

    class Meta:
        db_table = "roles"

    def __str__(self):
        return self.name


class Employee(BaseModel):

    branch = models.ForeignKey(
        "branches.Branch",
        on_delete=models.CASCADE,
        related_name="employees"
    )

    role = models.ForeignKey(
        Role,
        on_delete=models.PROTECT,
        related_name="employees"
    )

    employee_code = models.CharField(
        max_length=20,
        unique=True
    )

    full_name = models.CharField(max_length=100)

    phone = models.CharField(max_length=20)

    class Meta:
        db_table = "employees"

    def __str__(self):
        return self.full_name