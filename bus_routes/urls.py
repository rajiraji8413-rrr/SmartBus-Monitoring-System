
from django.urls import path
from .admin_dashboard import (
    update_passengers,
    download_bus_report_pdf,
    download_bus_report_excel,
)

urlpatterns = [
    path(
        'update-passengers/<int:bus_id>/',
        update_passengers,
        name='update_passengers'
    ),

    path(
        'download-pdf/',
        download_bus_report_pdf,
        name='download_bus_report_pdf'
    ),

    path(
        'download-excel/',
        download_bus_report_excel,
        name='download_bus_report_excel'
    ),
]
