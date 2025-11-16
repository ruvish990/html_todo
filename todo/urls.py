from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('list/', views.todo_list),
    path('add/', views.todo_create),
    path('update/<int:pk>/', views.todo_update),
    path('delete/<int:pk>/', views.todo_delete),
]
