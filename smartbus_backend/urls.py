from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from bus_routes.admin_dashboard import admin_dashboard

urlpatterns = [
    path('admin/', admin.site.urls),

    path('admin-dashboard/', admin_dashboard, name='admin_dashboard'),

    path('bus/', include('bus_routes.urls')),

    path('', include('passengers.urls')),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )