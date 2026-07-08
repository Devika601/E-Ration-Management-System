from django.db import models
from django.contrib.auth.models import User

class Stock(models.Model):
    item_name = models.CharField(max_length=100)
    quantity = models.IntegerField()
    price = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return self.item_name
class Profile(models.Model):
    CARD_TYPES = [
        ('APL', 'APL'),
        ('BPL', 'BPL'),
        ('AAY', 'AAY'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    card_type = models.CharField(max_length=10, choices=CARD_TYPES)
    monthly_quota = models.IntegerField(default=20)
    remaining_quota = models.IntegerField(default=20)

    def __str__(self):
        return self.user.username

class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    stock = models.ForeignKey(Stock, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    status = models.CharField(max_length=20, default="Pending")

    def __str__(self):
        return f"{self.user.username} - {self.stock.item_name}"