from django.contrib import admin
from .models import Restaurant, RestaurantContact , RestaurantSocial

admin.site.register(Restaurant)
admin.site.register(RestaurantContact)
admin.site.register(RestaurantSocial)