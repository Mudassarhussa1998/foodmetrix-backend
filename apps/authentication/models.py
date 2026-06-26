from django.db import models
from apps.common.models import BaseModel


class AuthProvider(models.TextChoices):
    GOOGLE = "GOOGLE", "Google"


class UserAccount(BaseModel):
    google_id = models.CharField(
        max_length=255,
        unique=True,
        null=True,
        blank=True,
    )

    email = models.EmailField(
        unique=True,
    )

    phone = models.CharField(
        max_length=20,
        unique=True,
        null=True,
        blank=True,
    )

    is_verified = models.BooleanField(default=False)

    auth_provider = models.CharField(
        max_length=20,
        choices=AuthProvider.choices,
        default=AuthProvider.GOOGLE,
    )

    last_login_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    class Meta:
        db_table = "user_accounts"

    def __str__(self):
        return self.email