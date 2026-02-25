
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('delete/<int:id>/', views.delete_task),
    path('complete/<int:id>/', views.toggle_complete),
    path('edit/<int:id>/', views.edit_task),
]
