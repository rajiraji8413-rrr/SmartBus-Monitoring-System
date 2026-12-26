
from django.db import models


class Bus(models.Model):
    bus_number = models.CharField(max_length=20, unique=True)
    bus_name = models.CharField(max_length=100)
    capacity = models.PositiveIntegerField(default=50)
    current_passengers = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.bus_number


class Route(models.Model):
    route_number = models.CharField(max_length=20)
    source = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    distance_km = models.FloatField(default=0)
    estimated_time = models.PositiveIntegerField(
        default=30,
        help_text="Time in minutes"
    )
    bus = models.ForeignKey(
        Bus,
        on_delete=models.CASCADE,
        related_name="routes"
    )

    def __str__(self):
        return f"{self.route_number}: {self.source} - {self.destination}"


class BusStop(models.Model):
    stop_name = models.CharField(max_length=100)
    stop_order = models.PositiveIntegerField()
    latitude = models.FloatField(default=0)
    longitude = models.FloatField(default=0)
    route = models.ForeignKey(
        Route,
        on_delete=models.CASCADE,
        related_name="stops"
    )

    class Meta:
        ordering = ["stop_order"]

    def __str__(self):
        return self.stop_name
