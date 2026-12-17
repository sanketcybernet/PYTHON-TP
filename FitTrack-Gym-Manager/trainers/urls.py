
from django.urls import path
from . import views

app_name = "trainers"

urlpatterns = [

    # Trainer Management
    path("", views.trainer_list, name="trainer_list"),
    path("add/", views.trainer_create, name="trainer_create"),
    path("<int:pk>/", views.trainer_detail, name="trainer_detail"),
    path("<int:pk>/edit/", views.trainer_edit, name="trainer_edit"),
    path("<int:pk>/delete/", views.trainer_delete, name="trainer_delete"),

    # Trainer Assignment Management
    path("assignments/", views.assignment_list, name="assignment_list"),
    path("assignments/add/", views.assignment_create, name="assignment_create"),
    path("assignments/<int:pk>/edit/", views.assignment_edit, name="assignment_edit"),
    path("assignments/<int:pk>/delete/", views.assignment_delete, name="assignment_delete"),

]
