from django.db import models

# Create your models here.

class Tour(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    destination_city = models.CharField(max_length=100)
    duration_days = models.IntegerField()
    

    def __str__(self):
        return f"{self.name} - {self.destination_city} ({self.duration_days} days) - ${self.price}"