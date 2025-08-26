from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
]
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),         # الصفحة الرئيسية
    path('about/', views.about, name='about') # صفحة about
]
