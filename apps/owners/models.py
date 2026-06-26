from django.db import models
from apps.common.models import BaseModel
from apps.authentication.models import UserAccount


class Owner(BaseModel):
    user_account = models.OneToOneField(
        UserAccount,
        on_delete=models.CASCADE,
        related_name="owner_profile",
    )

    full_name = models.CharField(max_length=150)

    phone = models.CharField(max_length=20)

    class Meta:
        db_table = "owners"

    def __str__(self):
        return self.full_name
    
