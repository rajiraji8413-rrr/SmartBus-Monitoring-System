
from django.contrib import admin
from django.core.exceptions import ValidationError
from .models import Bus, Route, BusStop


@admin.register(Bus)
class BusAdmin(admin.ModelAdmin):

    list_display = (
        'bus_number',
        'bus_name',
        'capacity',
        'current_passengers',
        'occupancy_percentage',
        'crowd_status',
    )

    list_editable = (
        'current_passengers',
    )

    search_fields = (
        'bus_number',
        'bus_name',
    )

    list_filter = (
        'capacity',
    )

    def occupancy_percentage(self, obj):
        if obj.capacity <= 0:
            return "0%"

        percentage = (
            obj.current_passengers / obj.capacity
        ) * 100

        return f"{percentage:.1f}%"

    occupancy_percentage.short_description = "Occupancy"

    def crowd_status(self, obj):
        if obj.capacity <= 0:
            return "Capacity not set"

        percentage = (
            obj.current_passengers / obj.capacity
        ) * 100

        if percentage <= 40:
            return "Low"

        elif percentage <= 75:
            return "Medium"

        return "High"

    crowd_status.short_description = "Crowd Level"

    def save_model(self, request, obj, form, change):
        if obj.current_passengers > obj.capacity:
            raise ValidationError(
                "Passenger count cannot exceed bus capacity."
            )

        super().save_model(request, obj, form, change)


@admin.register(Route)
class RouteAdmin(admin.ModelAdmin):

    list_display = (
        'route_number',
        'source',
        'destination',
        'distance_km',
        'estimated_time',
        'bus',
    )

    search_fields = (
        'route_number',
        'source',
        'destination',
    )


@admin.register(BusStop)
class BusStopAdmin(admin.ModelAdmin):

    list_display = (
        'stop_name',
        'route',
        'stop_order',
        'latitude',
        'longitude',
    )

    search_fields = ('stop_name',)

    list_filter = ('route',)
