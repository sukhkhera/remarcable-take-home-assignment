from django.contrib import admin
from .models import Products, Tags, Categories

# Register your models here.
admin.site.register(Products)
admin.site.register(Tags)
admin.site.register(Categories)