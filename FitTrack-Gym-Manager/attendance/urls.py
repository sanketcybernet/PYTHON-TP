
from django.urls import path
from . import views

app_name = 'attendance'

urlpatterns = [

    path('', views.attendance_list, name='attendance_list'),

    path('checkin/', views.attendance_checkin, name='attendance_checkin'),

    path('<int:pk>/checkout/', views.attendance_checkout, name='attendance_checkout'),

]
