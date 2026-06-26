from django.db import models
from apps.common.models import BaseModel
from apps.owners.models import Owner


class Restaurant(BaseModel):
    owner = models.OneToOneField(
        Owner,
        on_delete=models.CASCADE,
        related_name="restaurant",
    )

    name = models.CharField(max_length=150, unique=True)

    logo_url = models.TextField(blank=True, null=True)

    cover_image_url = models.TextField(blank=True, null=True)

    description = models.TextField(blank=True, null=True)

    email = models.EmailField(blank=True, null=True)

    currency = models.CharField(max_length=3, default="PKR")

    timezone = models.CharField(
        max_length=100,
        default="Asia/Karachi"
    )

    class Meta:
        db_table = "restaurants"

    def __str__(self):
        return self.name


class ContactType(models.TextChoices):
    MOBILE = "MOBILE", "Mobile"
    WHATSAPP = "WHATSAPP", "WhatsApp"
    LANDLINE = "LANDLINE", "Landline"


class RestaurantContact(BaseModel):
    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.CASCADE,
        related_name="contacts"
    )

    phone_number = models.CharField(max_length=20)

    contact_type = models.CharField(
        max_length=20,
        choices=ContactType.choices
    )

    class Meta:
        db_table = "restaurant_contacts"

    def __str__(self):
        return f"{self.restaurant.name} - {self.phone_number}"
    

class RestaurantSocial(BaseModel):
    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.CASCADE,
        related_name="social_links"
    )

    class Platform(models.TextChoices):
        FACEBOOK = "FACEBOOK", "Facebook"
        INSTAGRAM = "INSTAGRAM", "Instagram"
        TIKTOK = "TIKTOK", "TikTok"
        WEBSITE = "WEBSITE", "Website"
        TWITTER = "TWITTER", "Twitter"
        YOUTUBE = "YOUTUBE", "YouTube"

    platform = models.CharField(
        max_length=20,
        choices=Platform.choices
    )

    url = models.URLField()

    class Meta:
        db_table = "restaurant_socials"
        unique_together = ("restaurant", "platform")

    def __str__(self):
        return f"{self.restaurant.name} - {self.platform}"