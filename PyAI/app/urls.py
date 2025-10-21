from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login', views.loginPage, name='login'),
    path('signup', views.signupPage, name='signup'),
    path('signupAPI', views.signupAPI, name='signupAPI'),
    path('loginAPI', views.loginAPI, name='loginAPI'),
    path('api/ai_prompt/', views.ai_prompt, name='ai_prompt'),
]
