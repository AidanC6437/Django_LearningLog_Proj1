from django.urls import path, include 
from . import views

app_name = 'users'

urlpatterns = [
    path('', include('django.contrib.auth.urls')), #This line includes the default authentication URLs provided by Django, such as login, logout, password change, and password reset.
    path('register/', views.register, name='register'), #This line includes the URL patterns defined in the users application for user registration.
]