
from io import BytesIO

from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.http import HttpResponse

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

from .models import Bus, Route, BusStop


# ==========================================
# 1. ADMIN DASHBOARD
# ==========================================

@staff_member_required
def admin_dashboard(request):

    buses = Bus.objects.all()
    routes = Route.objects.select_related('bus').all()

    context = {
        'total_buses': buses.count(),
        'total_routes': routes.count(),
        'total_stops': BusStop.objects.count(),
        'total_passengers': sum(
            bus.current_passengers for bus in buses
        ),
        'buses': buses,
        'routes': routes,
    }

    return render(request, 'admin_dashboard.html', context)


# ==========================================
# 2. UPDATE PASSENGER COUNT
# ==========================================

@staff_member_required
@require_POST
def update_passengers(request, bus_id):

    bus = get_object_or_404(Bus, id=bus_id)

    try:
        count = int(request.POST.get('current_passengers', ''))

        if count < 0 or count > bus.capacity:
            messages.error(
                request,
                f"Passenger count must be between 0 and {bus.capacity}."
            )
        else:
            bus.current_passengers = count
            bus.save()

            messages.success(
                request,
                f"Passenger count updated for {bus.bus_number}."
            )

    except (ValueError, TypeError):
        messages.error(request, "Enter a valid passenger count.")

    return redirect('admin_dashboard')


# ==========================================
# 3. DOWNLOAD PDF REPORT
# ==========================================

@staff_member_required
def download_bus_report_pdf(request):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=landscape(A4)
    )

    styles = getSampleStyleSheet()
    elements = []

    buses = Bus.objects.all()
    routes = Route.objects.select_related('bus').all()
    stops = BusStop.objects.all()

    total_passengers = sum(
        bus.current_passengers for bus in buses
    )

    elements.append(
        Paragraph("SmartBus Monitoring System", styles["Title"])
    )

    elements.append(
        Paragraph("Admin Report", styles["Heading2"])
    )

    elements.append(Spacer(1, 15))

    summary_data = [
        ["Total Buses", "Total Routes", "Total Stops", "Total Passengers"],
        [
            str(buses.count()),
            str(routes.count()),
            str(stops.count()),
            str(total_passengers),
        ],
    ]

    summary_table = Table(summary_data)

    summary_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#222222")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("BACKGROUND", (0, 1), (-1, 1), colors.HexColor("#eeeeee")),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("GRID", (0, 0), (-1, -1), 1, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8),
    ]))

    elements.append(summary_table)
    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph("Bus Details", styles["Heading2"])
    )

    bus_data = [
        ["Bus Number", "Bus Name", "Capacity", "Passengers", "Crowd Level"]
    ]

    for bus in buses:

        percentage = (
            bus.current_passengers / bus.capacity * 100
            if bus.capacity > 0 else 0
        )

        if percentage <= 40:
            crowd = "Low"
        elif percentage <= 75:
            crowd = "Medium"
        else:
            crowd = "High"

        bus_data.append([
            bus.bus_number,
            bus.bus_name,
            str(bus.capacity),
            str(bus.current_passengers),
            f"{crowd} ({percentage:.1f}%)",
        ])

    bus_table = Table(bus_data, repeatRows=1)

    bus_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#222222")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 1, colors.grey),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("PADDING", (0, 0), (-1, -1), 7),
    ]))

    elements.append(bus_table)
    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph("Route Details", styles["Heading2"])
    )

    route_data = [
        ["Route Number", "Source", "Destination", "Bus Number"]
    ]

    for route in routes:
        route_data.append([
            route.route_number,
            route.source,
            route.destination,
            str(route.bus),
        ])

    route_table = Table(route_data, repeatRows=1)

    route_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#222222")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 1, colors.grey),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("PADDING", (0, 0), (-1, -1), 7),
    ]))

    elements.append(route_table)

    document.build(elements)

    pdf = buffer.getvalue()
    buffer.close()

    response = HttpResponse(
        pdf,
        content_type="application/pdf"
    )

    response["Content-Disposition"] = (
        'attachment; filename="SmartBus_Admin_Report.pdf"'
    )

    return response


# ==========================================
# 4. DOWNLOAD EXCEL REPORT
# ==========================================

@staff_member_required
def download_bus_report_excel(request):

    workbook = Workbook()

    # BUS DETAILS SHEET
    bus_sheet = workbook.active
    bus_sheet.title = "Bus Details"

    bus_sheet.append([
        "Bus Number",
        "Bus Name",
        "Capacity",
        "Passengers",
        "Available Seats",
        "Occupancy Percentage",
        "Crowd Level",
    ])

    for bus in Bus.objects.all():

        percentage = (
            bus.current_passengers / bus.capacity * 100
            if bus.capacity > 0 else 0
        )

        if percentage <= 40:
            crowd = "Low"
        elif percentage <= 75:
            crowd = "Medium"
        else:
            crowd = "High"

        bus_sheet.append([
            bus.bus_number,
            bus.bus_name,
            bus.capacity,
            bus.current_passengers,
            max(0, bus.capacity - bus.current_passengers),
            round(percentage, 1),
            crowd,
        ])

    # ROUTE DETAILS SHEET
    route_sheet = workbook.create_sheet("Route Details")

    route_sheet.append([
        "Route Number",
        "Source",
        "Destination",
        "Bus Number",
    ])

    for route in Route.objects.select_related('bus').all():
        route_sheet.append([
            route.route_number,
            route.source,
            route.destination,
            str(route.bus),
        ])

    # BUS STOPS SHEET
    stop_sheet = workbook.create_sheet("Bus Stops")

    stop_sheet.append(["Bus Stop"])

    for stop in BusStop.objects.all():
        stop_sheet.append([str(stop)])

    # SUMMARY SHEET
    summary_sheet = workbook.create_sheet("Summary", 0)

    summary_sheet.append(["SmartBus Monitoring System"])
    summary_sheet.append(["Admin Report"])
    summary_sheet.append([])
    summary_sheet.append(["Total Buses", Bus.objects.count()])
    summary_sheet.append(["Total Routes", Route.objects.count()])
    summary_sheet.append(["Total Stops", BusStop.objects.count()])
    summary_sheet.append([
        "Total Passengers",
        sum(bus.current_passengers for bus in Bus.objects.all())
    ])

    # STYLE ALL SHEETS
    for sheet in workbook.worksheets:

        sheet.freeze_panes = "A2"

        for cell in sheet[1]:
            cell.font = Font(
                bold=True,
                color="FFFFFF"
            )
            cell.fill = PatternFill(
                start_color="222222",
                end_color="222222",
                fill_type="solid"
            )
            cell.alignment = Alignment(horizontal="center")

        for column in sheet.columns:

            max_length = 0
            column_letter = column[0].column_letter

            for cell in column:
                if cell.value is not None:
                    max_length = max(
                        max_length,
                        len(str(cell.value))
                    )

            sheet.column_dimensions[column_letter].width = (
                max_length + 5
            )

    buffer = BytesIO()
    workbook.save(buffer)

    excel_file = buffer.getvalue()
    buffer.close()

    response = HttpResponse(
        excel_file,
        content_type=(
            "application/vnd.openxmlformats-officedocument."
            "spreadsheetml.sheet"
        )
    )

    response["Content-Disposition"] = (
        'attachment; filename="SmartBus_Admin_Report.xlsx"'
    )

    return response
