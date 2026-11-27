from django.contrib import admin
from django.urls import path, include

from inventory.views import product_list

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("inventory.urls")),
]
