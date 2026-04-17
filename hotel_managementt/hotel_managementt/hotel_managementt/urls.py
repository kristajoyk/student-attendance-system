from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('rooms/', include('rooms.urls')),
    path('guests/', include('payments.urls')),
    path('payments/', include('payments.urls')),
    path('reports/', include('reports.urls')),
]
