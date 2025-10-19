from django.urls import path
from . import views

urlpatterns = [
    path('ping/', views.ping, name='ping'),
    path('plan-trip/', views.plan_trip, name='plan_trip'),
    path('generate-log/', views.generate_log, name='generate_log'),
]
