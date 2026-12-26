
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_GET

from .forms import PassengerRegistrationForm
from bus_routes.models import Bus, Route, BusStop
from crowd_ai.views import predict_crowd


# ==========================================
# 1. PASSENGER REGISTRATION
# ==========================================

def register(request):

    if request.method == 'POST':

        form = PassengerRegistrationForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Registration successful! Please log in."
            )

            return redirect('passenger_login')

    else:
        form = PassengerRegistrationForm()

    return render(request, 'register.html', {'form': form})


# ==========================================
# 2. PASSENGER LOGIN
# ==========================================

def passenger_login(request):

    if request.method == 'POST':

        email = request.POST.get('email')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=email,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('passenger_dashboard')

        messages.error(request, "Invalid email or password.")

    return render(request, 'login.html')


# ==========================================
# 3. PASSENGER DASHBOARD + FIND BUS
# ==========================================

@login_required(login_url='/login/')
def passenger_dashboard(request):

    routes = Route.objects.select_related(
        'bus'
    ).prefetch_related('stops')

    buses = Bus.objects.all()

    # Calculate current crowd level

    for bus in buses:

        if bus.capacity > 0:
            percentage = (
                bus.current_passengers / bus.capacity
            ) * 100
        else:
            percentage = 0

        bus.occupancy_percentage = round(percentage, 1)

        if percentage <= 40:
            bus.crowd_status = "Low"
            bus.crowd_message = "Seats available"
            bus.crowd_color = "low"

        elif percentage <= 75:
            bus.crowd_status = "Medium"
            bus.crowd_message = "Moderate crowd"
            bus.crowd_color = "medium"

        else:
            bus.crowd_status = "High"
            bus.crowd_message = (
                "Heavy crowd! Limited seats available"
            )
            bus.crowd_color = "high"

    # ======================================
    # FIND BUS FUNCTIONALITY
    # ======================================

    search_source = request.GET.get('source', '').strip()

    search_destination = request.GET.get(
        'destination', ''
    ).strip()

    search_results = []
    search_performed = False

    if search_source and search_destination:

        search_performed = True

        for route in routes:

            stops = list(
                route.stops.order_by('stop_order')
            )

            source_index = None
            destination_index = None

            for index, stop in enumerate(stops):

                if stop.stop_name.lower() == search_source.lower():
                    source_index = index

                if stop.stop_name.lower() == search_destination.lower():
                    destination_index = index

            if (
                source_index is not None
                and destination_index is not None
                and source_index < destination_index
            ):

                bus = route.bus

                if bus.capacity > 0:
                    occupancy = (
                        bus.current_passengers / bus.capacity
                    ) * 100
                else:
                    occupancy = 0

                if occupancy <= 40:
                    crowd_status = "Low"

                elif occupancy <= 75:
                    crowd_status = "Medium"

                else:
                    crowd_status = "High"

                search_results.append({

                    'route': route,

                    'bus': bus,

                    'source': stops[source_index].stop_name,

                    'destination': stops[destination_index].stop_name,

                    'stops_between': stops[
                        source_index:destination_index + 1
                    ],

                    'occupancy': round(occupancy, 1),

                    'crowd_status': crowd_status,

                })

    # ======================================
    # BUS STOP JSON DATA FOR MAP
    # ======================================

    bus_stops = []

    first_route = routes.first()

    if first_route:

        bus_stops = list(
            first_route.stops.values(
                'stop_name',
                'latitude',
                'longitude'
            )
        )

    # ======================================
    # DASHBOARD CONTEXT
    # ======================================

    context = {

        'routes': routes,

        'buses': buses,

        'total_buses': buses.count(),

        'total_routes': routes.count(),

        'bus_stops': bus_stops,

        'search_source': search_source,

        'search_destination': search_destination,

        'search_results': search_results,

        'search_performed': search_performed,

    }

    return render(request, 'dashboard.html', context)


# ==========================================
# 4. PASSENGER LOGOUT
# ==========================================

@login_required(login_url='/login/')
def passenger_logout(request):

    logout(request)

    return redirect('passenger_login')


# ==========================================
# 5. LIVE BUS DATA API + CROWD PREDICTION
# ==========================================

@login_required(login_url='/login/')
@require_GET
def live_bus_data(request):

    route = Route.objects.select_related('bus').first()

    if not route:

        return JsonResponse({
            'success': False,
            'message': 'No bus route available'
        }, status=404)

    bus = route.bus

    # Current occupancy calculation

    if bus.capacity > 0:

        percentage = (
            bus.current_passengers / bus.capacity
        ) * 100

    else:
        percentage = 0

    # Current crowd status

    if percentage <= 40:

        crowd_status = "Low"
        crowd_message = "Seats available"

    elif percentage <= 75:

        crowd_status = "Medium"
        crowd_message = "Moderate crowd"

    else:

        crowd_status = "High"
        crowd_message = (
            "Heavy crowd! Limited seats available"
        )

    # ======================================
    # CROWD PREDICTION
    # ======================================

    prediction = predict_crowd(
        bus.current_passengers,
        bus.capacity
    )

    # ======================================
    # API RESPONSE
    # ======================================

    return JsonResponse({

        'success': True,

        'route_number': route.route_number,

        'bus_number': bus.bus_number,

        'passengers': bus.current_passengers,

        'capacity': bus.capacity,

        'occupancy_percentage': round(percentage, 1),

        'crowd_status': crowd_status,

        'crowd_message': crowd_message,

        'predicted_passengers': prediction['predicted_passengers'],

        'predicted_occupancy': prediction['predicted_occupancy'],

        'predicted_crowd_status': prediction['predicted_crowd_status'],

        'prediction_message': prediction['prediction_message'],

    })
