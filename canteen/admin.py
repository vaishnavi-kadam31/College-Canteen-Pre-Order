from django.contrib import admin
from .models import FoodItem, FoodOrder

@admin.register(FoodItem)
class FoodItemAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "is_available")
    list_filter = ("is_available",)
    search_fields = ("name",)

@admin.register(FoodOrder)
class FoodOrderAdmin(admin.ModelAdmin):
    list_display = ("id", "student_name", "student_id", "food_item", "quantity", "pickup_time", "status")
    list_filter = ("status", "ordered_at")
    search_fields = ("student_name", "student_id")
