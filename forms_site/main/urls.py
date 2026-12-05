from django.urls import path

from . import views


app_name = 'main'
urlpatterns = [
    path('', views.index, name='index'),
    path('login/', views.login, name='login'),
    path('numbers/', views.numbers, name='numbers'),
    path('registration/', views.registration, name='registration'),
    path('programmer-day/', views.programmer_day, name='programmer_day'),
]
