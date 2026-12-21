from django.db import models

# Creating models here.
from django.db import models
from django.contrib.auth.models import User

class Expense(models.Model):
    CATEGORY_CHOICES = [
        ('Food', 'Food & Tea'),
        ('Transport', 'Transport / Pathao'),
        ('College', 'College & Books'),
        ('Bills', 'Recharge & Bills'),
        ('Other', 'Other'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='Other')
    date = models.DateField()

    def __str__(self):
        return f"{self.title} - Rs. {self.amount}"

