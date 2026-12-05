from django import forms
from django.contrib.auth.hashers import check_password, make_password


ACCOUNTS = {
    'admin': {'password': make_password('Admin12345!'), 'role': 'Адміністратор'},
    'user': {'password': make_password('User12345!'), 'role': 'Користувач'},
}


class LoginForm(forms.Form):
    username = forms.CharField(label='Логін', max_length=50)
    password = forms.CharField(label='Пароль', widget=forms.PasswordInput)

    def clean(self):
        data = super().clean()
        username = data.get('username')
        password = data.get('password')
        if username and password:
            account = ACCOUNTS.get(username)
            encoded = account['password'] if account else ACCOUNTS['user']['password']
            valid = check_password(password, encoded)
            if not account or not valid:
                raise forms.ValidationError('Неправильний логін або пароль.')
            data['role'] = account['role']
        return data


class NumbersForm(forms.Form):
    first = forms.DecimalField(label='Перше число', max_digits=15, decimal_places=6)
    second = forms.DecimalField(label='Друге число', max_digits=15, decimal_places=6)
    third = forms.DecimalField(label='Третє число', max_digits=15, decimal_places=6)
    operation = forms.ChoiceField(
        label='Що обчислити?',
        choices=[('min', 'Мінімум'), ('max', 'Максимум'), ('mean', 'Середнє арифметичне')],
        widget=forms.RadioSelect,
        initial='min',
        error_messages={'invalid_choice': 'Виберіть одну із запропонованих операцій.'},
    )


class RegistrationForm(forms.Form):
    first_name = forms.CharField(label='Ім’я', min_length=2, max_length=50)
    last_name = forms.CharField(label='Прізвище', min_length=2, max_length=50)
    age = forms.IntegerField(
        label='Вік', min_value=1, max_value=120,
        error_messages={
            'invalid': 'Введіть вік цілим числом.',
            'min_value': 'Вік має бути не менше 1 року.',
            'max_value': 'Вік має бути не більше 120 років.',
        },
    )
    email = forms.EmailField(label='Email', max_length=254,
                             error_messages={'invalid': 'Введіть коректний email.'})
    gender = forms.ChoiceField(
        label='Стать',
        choices=[('', 'Оберіть варіант'), ('female', 'Жіноча'), ('male', 'Чоловіча'), ('other', 'Не вказувати')],
    )
    address = forms.CharField(label='Адреса доставки', min_length=10, max_length=300,
                              widget=forms.Textarea(attrs={'rows': 3}))
    subscribe = forms.BooleanField(
        label='Бажаєте підписатися на новини нашого інтернет-магазину?', required=False,
    )


class ProgrammerDayForm(forms.Form):
    year = forms.IntegerField(
        label='Рік', min_value=1, max_value=9999,
        widget=forms.TextInput(attrs={'inputmode': 'numeric', 'placeholder': 'Наприклад, 2021'}),
        error_messages={
            'invalid': 'Введіть рік цілим числом.',
            'min_value': 'Рік має бути в діапазоні від 1 до 9999.',
            'max_value': 'Рік має бути в діапазоні від 1 до 9999.',
        },
    )
