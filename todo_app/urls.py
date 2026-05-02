from django.urls import path
from . import views

urlpatterns = [
    path('', views.task_list, name='list'),
    path('create/', views.create_task, name='create'),
    path('update/<int:pk>/', views.update_task, name='task-update'),
    path('delete/<int:pk>/', views.delete_task, name='task-delete'),
    path('register/', views.register, name='register'),
    path('all/', views.all_tasks, name='all_tasks'),
    path('completed/', views.completed_tasks, name='completed_tasks'),
    path('toggle/<int:pk>/', views.toggle_complete, name='toggle'),
]