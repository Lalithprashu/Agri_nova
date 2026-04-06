from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('suggest/', views.suggest_fertilizer, name='suggest_fertilizer'),
    path('about/', views.about, name='about'),
]
