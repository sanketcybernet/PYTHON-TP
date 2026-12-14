from django.urls import path
from . import views

urlpatterns = [
    path('students/', views.student_list),
    path('students/<int:roll_no>/', views.student_detail),
]