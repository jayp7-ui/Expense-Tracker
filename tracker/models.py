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
    PAYMENT_CHOICES = [
        ('Cash', 'Cash'),
        ('eSewa', 'eSewa'),
        ('Khalti', 'Khalti'),
        ('Bank', 'Mobile Banking'),
    ]


    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='Other')
    payment_method = models.CharField(max_length=20, choices=PAYMENT_CHOICES, default='Cash')
    notes = models.TextField(blank=True, null=True)
    date = models.DateField()

    def __str__(self):
        return f"{self.title} - Rs. {self.amount}"

class Income(models.Model):
    SOURCE_CHOICES = [
        ('Pocket Money', 'Pocket Money'),
        ('Freelance', 'Freelance / Project'),
        ('Salary', 'Salary / Stipend'),
        ('Other', 'Other'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    source = models.CharField(max_length=20, choices=SOURCE_CHOICES, default='Pocket Money')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField()

    def __str__(self):
        return f"{self.source} - Rs. {self.amount}"


class Budget(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    monthly_limit = models.DecimalField(max_digits=10, decimal_places=2, default=10000)

    def __str__(self):
        return f"{self.user.username} - Limit: Rs. {self.monthly_limit}"

