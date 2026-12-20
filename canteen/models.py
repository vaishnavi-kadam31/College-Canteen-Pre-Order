from django.db import models

class FoodItem(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=7, decimal_places=2)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class FoodOrder(models.Model):
    STATUS_CHOICES = [
        ("Received", "Received"),
        ("Preparing", "Preparing"),
        ("Ready", "Ready"),
        ("Collected", "Collected"),
    ]
    student_name = models.CharField(max_length=100)
    student_id = models.CharField(max_length=30)
    food_item = models.ForeignKey(FoodItem, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField(default=1)
    pickup_time = models.TimeField()
    ordered_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Received")

    @property
    def total_price(self):
        return self.food_item.price * self.quantity

    def __str__(self):
        return f"{self.student_name} - {self.food_item.name}"
