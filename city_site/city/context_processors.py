def navigation(request):
    return {
        'navigation': [
            {'url': 'city:home', 'title': 'Головна', 'section': 'home'},
            {'url': 'city:news', 'title': 'Новини', 'section': 'news'},
            {'url': 'city:management', 'title': 'Керівництво', 'section': 'management'},
            {'url': 'city:facts', 'title': 'Факти', 'section': 'facts'},
            {'url': 'city:history', 'title': 'Історія', 'section': 'history'},
            {'url': 'city:contacts', 'title': 'Контакти', 'section': 'contacts'},
        ],
    }
