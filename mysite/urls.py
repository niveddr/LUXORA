from django.contrib import admin
from django.urls import path, include
from hotel.views import hotel_view
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('hotel/', hotel_view),
    path('', include('hotel.urls')),
]

# PROGRAM 7 - Serve uploaded media files
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,
                          document_root=settings.MEDIA_ROOT)
