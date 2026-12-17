
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    path('dashboard/', include('dashboard.urls')),

    path('members/', include('members.urls')),

    path('memberships/', include('memberships.urls')),

    path('attendance/', include('attendance.urls')),

    path('trainers/', include('trainers.urls')),

    path('payments/', include('payments.urls')),
]
