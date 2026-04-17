from django.db import models
from rooms.models import Room

class Payment(models.Model):
    PAYMENT_TYPE_CHOICES = [
        ('Mobile Money', 'Mobile Money'),
        ('Cash', 'Cash'),
    ]

    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_type = models.CharField(max_length=20, choices=PAYMENT_TYPE_CHOICES)
    payment_date = models.DateField()
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    
    def __str__(self):
        return f"{self.payment_type} - {self.amount} on {self.payment_date}"

# Create your models here.
