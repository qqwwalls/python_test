from django.urls import path

from . import views


app_name = 'contacts'
urlpatterns = [
    path('', views.contact_list, name='list'),
    path('contacts/add/', views.contact_create, name='create'),
    path('contacts/<int:pk>/edit/', views.contact_update, name='update'),
    path('contacts/<int:pk>/delete/', views.contact_delete, name='delete'),
]
