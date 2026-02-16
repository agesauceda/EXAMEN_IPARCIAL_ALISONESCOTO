from django.urls import path
from . import views

app_name = 'imc_calculadora'

urlpatterns = [
    path('', views.imc_calculadora_view, name='calculadora'),
]