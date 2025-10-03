from django.urls import path
from . import views

app_name = 'forestvision'

urlpatterns = [
    path('', views.home, name='home'),
]
