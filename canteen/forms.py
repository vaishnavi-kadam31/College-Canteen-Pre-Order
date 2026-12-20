from django import forms
from .models import FoodOrder, FoodItem

class FoodOrderForm(forms.ModelForm):
    class Meta:
        model = FoodOrder
        fields = ["student_name", "student_id", "food_item", "quantity", "pickup_time"]
        widgets = {
            "pickup_time": forms.TimeInput(attrs={"type": "time"}),
            "quantity": forms.NumberInput(attrs={"min": 1}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["food_item"].queryset = FoodItem.objects.filter(is_available=True)
