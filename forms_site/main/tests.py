from django.test import Client, SimpleTestCase


class HomeworkFormsTests(SimpleTestCase):
    def test_all_pages_open_and_show_forms(self):
        self.assertEqual(self.client.get('/').status_code, 200)
        for url in ['/login/', '/numbers/', '/registration/', '/programmer-day/']:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 200)
                self.assertContains(response, 'csrfmiddlewaretoken')

    def test_both_login_roles_and_wrong_credentials(self):
        for username, password, role in [('admin', 'Admin12345!', 'Адміністратор'), ('user', 'User12345!', 'Користувач')]:
            response = self.client.post('/login/', {'username': username, 'password': password})
            self.assertContains(response, f'Рівень доступу: {role}')
        for username, password in [('admin', 'wrong'), ('unknown', 'User12345!')]:
            response = self.client.post('/login/', {'username': username, 'password': password})
            self.assertContains(response, 'Неправильний логін або пароль.')
            self.assertIsNone(response.context['result'])

    def test_all_number_operations(self):
        for operation, result in [('min', '-3'), ('max', '6'), ('mean', '2')]:
            response = self.client.post('/numbers/', {'first': '-3', 'second': '3', 'third': '6', 'operation': operation})
            self.assertTrue(response.context['form'].is_valid())
            self.assertTrue(response.context['result'].endswith(f': {result}'))
        response = self.client.post('/numbers/', {'first': '1.5', 'second': '2.5', 'third': '3.5', 'operation': 'mean'})
        self.assertEqual(response.context['result'], 'Середнє арифметичне: 2.5')

    def test_invalid_numbers_and_operation_are_rejected(self):
        for first, operation in [('abc', 'min'), ('NaN', 'min'), ('1', 'unknown')]:
            response = self.client.post('/numbers/', {'first': first, 'second': '2', 'third': '3', 'operation': operation})
            self.assertFalse(response.context['form'].is_valid())
            self.assertIsNone(response.context['result'])

    def test_registration_with_and_without_subscription(self):
        data = {'first_name': 'Олена', 'last_name': 'Тест', 'age': '20', 'email': 'test@example.com', 'gender': 'female', 'address': 'Одеса, вул. Прикладна, 10'}
        for subscribe, label in [('', 'Ні'), ('on', 'Так')]:
            response = self.client.post('/registration/', {**data, 'subscribe': subscribe})
            self.assertTrue(response.context['form'].is_valid())
            self.assertIn(('Підписка на новини', label), response.context['profile'])
            self.assertIn(('Стать', 'Жіноча'), response.context['profile'])
            self.assertContains(response, 'Одеса, вул. Прикладна, 10')
        response = self.client.post('/registration/', {**data, 'age': '-1', 'email': 'bad', 'address': 'x'})
        self.assertEqual(set(response.context['form'].errors), {'age', 'email', 'address'})
        self.assertIsNone(response.context['profile'])

    def test_programmer_day_normal_leap_and_century_years(self):
        for year, result in [(2021, '13 вересня (понеділок)'), (2024, '12 вересня (четвер)'), (1900, '13 вересня'), (2000, '12 вересня'), (1, '13 вересня'), (9999, '13 вересня')]:
            response = self.client.post('/programmer-day/', {'year': str(year)})
            self.assertContains(response, result)
        for year in ['0', '10000', 'abc']:
            response = self.client.post('/programmer-day/', {'year': year})
            self.assertFalse(response.context['form'].is_valid())
            self.assertIsNone(response.context['result'])

    def test_empty_post_is_invalid_for_every_form(self):
        for url in ['/login/', '/numbers/', '/registration/', '/programmer-day/']:
            response = self.client.post(url, {})
            self.assertFalse(response.context['form'].is_valid())

    def test_post_requires_csrf_token(self):
        client = Client(enforce_csrf_checks=True)
        for url in ['/login/', '/numbers/', '/registration/', '/programmer-day/']:
            self.assertEqual(client.post(url, {}).status_code, 403)
