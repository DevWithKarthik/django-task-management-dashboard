from django.urls import path
from . import views

urlpatterns = [
    
    path('', views.manager_info_view, name='manager_info'),
    path('add/', views.add_task, name='add_task'),
    path('edit/<int:id>/', views.edit_task, name='edit_task'),
    
]