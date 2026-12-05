from django.shortcuts import render

from .data import CONTACTS, FACTS, MANAGEMENT, NEWS, PEOPLE, PHOTOS, UNESCO_URL


def home(request):
    return render(request, 'city/index.html', {
        'section': 'home', 'news': NEWS, 'hero': PHOTOS[0],
    })


def news(request):
    return render(request, 'city/news.html', {'section': 'news', 'news': NEWS})


def management(request):
    return render(request, 'city/management.html', {
        'section': 'management', 'managers': MANAGEMENT,
    })


def facts(request):
    return render(request, 'city/facts.html', {
        'section': 'facts', 'facts': FACTS, 'source': UNESCO_URL,
    })


def contacts(request):
    return render(request, 'city/contacts.html', {
        'section': 'contacts', 'contacts': CONTACTS,
    })


def history(request):
    return render(request, 'city/history.html', {
        'section': 'history', 'history_page': 'overview', 'source': UNESCO_URL,
    })


def people(request):
    return render(request, 'city/people.html', {
        'section': 'history', 'history_page': 'people', 'people': PEOPLE,
    })


def photos(request):
    return render(request, 'city/photos.html', {
        'section': 'history', 'history_page': 'photos', 'photos': PHOTOS,
    })
