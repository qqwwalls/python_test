from django.urls import path, re_path

from . import views


app_name = 'city'

urlpatterns = [
    path('', views.home, name='home'),
    path('news', views.news, name='news'),
    path('management', views.management, name='management'),
    path('facts', views.facts, name='facts'),
    path('contacts', views.contacts, name='contacts'),
    path('history', views.history, name='history'),
    path('history/people', views.people, name='people'),
    path('history/photos', views.photos, name='photos'),
    re_path(r'^news/.*$', views.news),
    re_path(r'^management/.*$', views.management),
    re_path(r'^facts/.*$', views.facts),
    re_path(r'^contacts/.*$', views.contacts),
    re_path(r'^history/people/.*$', views.people),
    re_path(r'^history/photos/.*$', views.photos),
    re_path(r'^history/.*$', views.history),
]
