from django.contrib.staticfiles import finders
from django.test import SimpleTestCase, override_settings
from django.urls import reverse

from .data import PHOTOS


class CityRoutingTests(SimpleTestCase):
    pages = {
        'home': 'city/index.html',
        'news': 'city/news.html',
        'management': 'city/management.html',
        'facts': 'city/facts.html',
        'contacts': 'city/contacts.html',
        'history': 'city/history.html',
        'people': 'city/people.html',
        'photos': 'city/photos.html',
    }

    def test_all_pages_and_trailing_slashes(self):
        for name, template in self.pages.items():
            url = reverse(f'city:{name}')
            for address in {url, url.rstrip('/') + '/'}:
                with self.subTest(address=address):
                    response = self.client.get(address)
                    self.assertEqual(response.status_code, 200)
                    self.assertTemplateUsed(response, template)
                    self.assertTemplateUsed(response, 'city/layout.html')

    def test_unknown_paths_inside_sections_show_the_section(self):
        for section in ['news', 'management', 'facts', 'contacts']:
            for suffix in ['satisfaction', 'angie', 'wildhorses', 'one/two/three']:
                with self.subTest(section=section, suffix=suffix):
                    response = self.client.get(f'/{section}/{suffix}')
                    self.assertEqual(response.status_code, 200)
                    self.assertTemplateUsed(response, self.pages[section])
                    self.assertEqual(response.context['section'], section)

    def test_history_subsections_take_priority_over_history_fallback(self):
        addresses = {
            '/history/unknown': 'history',
            '/history/people/unknown/path': 'people',
            '/history/photos/unknown/path': 'photos',
            '/history/people-extra': 'history',
            '/history/photos-extra': 'history',
        }
        for address, page in addresses.items():
            with self.subTest(address=address):
                response = self.client.get(address)
                self.assertEqual(response.status_code, 200)
                self.assertTemplateUsed(response, self.pages[page])

    @override_settings(DEBUG=False)
    def test_similar_unknown_root_sections_return_404(self):
        for address in ['/newsletter', '/management-extra', '/facts-extra', '/contacts-extra', '/history-extra', '/unknown']:
            with self.subTest(address=address):
                response = self.client.get(address)
                self.assertEqual(response.status_code, 404)
                self.assertTemplateUsed(response, '404.html')
                self.assertContains(response, 'На головну', status_code=404)

    def test_navigation_connects_main_and_history_pages(self):
        for name in self.pages:
            response = self.client.get(reverse(f'city:{name}'))
            for destination in ['home', 'news', 'management', 'facts', 'history', 'contacts']:
                self.assertContains(response, f'href="{reverse(f"city:{destination}")}"')
        for name in ['history', 'people', 'photos']:
            response = self.client.get(reverse(f'city:{name}'))
            for destination in ['history', 'people', 'photos']:
                self.assertContains(response, f'href="{reverse(f"city:{destination}")}"')

    def test_contacts_have_callable_phone_numbers(self):
        response = self.client.get(reverse('city:contacts'))
        for phone in ['1535', '112', '101', '102', '103', '104']:
            self.assertContains(response, f'href="tel:{phone}"')

    def test_historical_images_are_local_and_have_sources(self):
        response = self.client.get(reverse('city:photos'))
        for photo in PHOTOS:
            with self.subTest(photo=photo['title']):
                self.assertIsNotNone(finders.find(photo['image']))
                self.assertContains(response, photo['source'])
                self.assertContains(response, photo['title'])
