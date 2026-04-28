from django.urls import path
from . import views

urlpatterns = [
    path('hello/', views.hello_world, name='hello_world'),
    path('hello-class/', views.HelloWorldView.as_view(), name='hello_world_class'),
    path('reservation', views.home),
]