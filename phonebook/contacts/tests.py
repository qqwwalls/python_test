from django.test import Client, TestCase
from django.urls import reverse

from .models import Contact


class PhonebookTests(TestCase):
    def setUp(self):
        self.data = {
            'first_name': 'Олена', 'last_name': 'Тест',
            'email': 'olena@example.com', 'phone': '+380 50 123 45 67', 'notes': 'Навчальний контакт',
        }
        self.contact = Contact.objects.create(**self.data)

    def test_list_shows_all_contact_fields(self):
        response = self.client.get('/')
        for value in self.data.values():
            self.assertContains(response, value)

    def test_create_saves_contact_and_redirects(self):
        response = self.client.post(reverse('contacts:create'), {**self.data, 'first_name': 'Анна'})
        self.assertRedirects(response, '/')
        self.assertEqual(Contact.objects.count(), 2)
        self.assertEqual(Contact.objects.get(first_name='Анна').email, self.data['email'])

    def test_invalid_contact_does_not_save(self):
        response = self.client.post(reverse('contacts:create'), {**self.data, 'email': 'invalid', 'phone': 'abc'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(set(response.context['form'].errors), {'email', 'phone'})
        self.assertEqual(Contact.objects.count(), 1)

    def test_edit_form_contains_existing_data(self):
        response = self.client.get(reverse('contacts:update', args=[self.contact.pk]))
        self.assertEqual(response.context['form'].initial['first_name'], 'Олена')

    def test_edit_updates_existing_record(self):
        response = self.client.post(reverse('contacts:update', args=[self.contact.pk]), {**self.data, 'phone': '+380 67 123 45 67'})
        self.assertRedirects(response, '/')
        self.contact.refresh_from_db()
        self.assertEqual(self.contact.phone, '+380 67 123 45 67')
        self.assertEqual(Contact.objects.count(), 1)

    def test_delete_get_only_shows_confirmation(self):
        response = self.client.get(reverse('contacts:delete', args=[self.contact.pk]))
        self.assertContains(response, 'Підтвердити видалення')
        self.assertTrue(Contact.objects.filter(pk=self.contact.pk).exists())

    def test_delete_post_removes_record(self):
        response = self.client.post(reverse('contacts:delete', args=[self.contact.pk]))
        self.assertRedirects(response, '/')
        self.assertFalse(Contact.objects.filter(pk=self.contact.pk).exists())

    def test_unicode_search_by_name_or_surname(self):
        Contact.objects.create(**{**self.data, 'first_name': 'Іван', 'last_name': 'Інший'})
        for query in ['ОЛЕНА', 'олЕ', 'ТЕСТ', ' тест ']:
            with self.subTest(query=query):
                response = self.client.get('/', {'q': query})
                self.assertContains(response, 'Олена Тест')
                self.assertNotContains(response, 'Іван Інший')

    def test_no_results_and_empty_database(self):
        self.assertContains(self.client.get('/', {'q': 'Відсутній'}), 'Контактів не знайдено')
        Contact.objects.all().delete()
        self.assertContains(self.client.get('/'), 'Поки що тут порожньо')

    def test_missing_contact_returns_404(self):
        for name in ['update', 'delete']:
            self.assertEqual(self.client.get(reverse(f'contacts:{name}', args=[99999])).status_code, 404)

    def test_post_requires_csrf(self):
        client = Client(enforce_csrf_checks=True)
        for url in [reverse('contacts:create'), reverse('contacts:update', args=[self.contact.pk]), reverse('contacts:delete', args=[self.contact.pk])]:
            self.assertEqual(client.post(url, self.data).status_code, 403)
        self.assertEqual(Contact.objects.count(), 1)

    def test_notes_are_optional_and_html_is_escaped(self):
        response = self.client.post(reverse('contacts:create'), {**self.data, 'notes': ''})
        self.assertRedirects(response, '/')
        self.contact.notes = '<script>alert(1)</script>'
        self.contact.save()
        response = self.client.get('/')
        self.assertNotContains(response, '<script>alert(1)</script>')
        self.assertContains(response, '&lt;script&gt;alert(1)&lt;/script&gt;')
