from django.db import models

class Room(models.Model):
    ROOM_STATUS = (
        ('Occupied', 'Occupied'),
        ('Not Occupied', 'Not Occupied'),
    )

    room_number = models.CharField(max_length=10)
    room_category = models.CharField(max_length=50)
    room_status = models.CharField(max_length=20, choices=ROOM_STATUS)

    def __str__(self):
        return self.room_number
# Create your models here.
