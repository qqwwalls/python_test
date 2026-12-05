from datetime import date, timedelta

from django.shortcuts import render
from django.views.decorators.http import require_http_methods

from .forms import LoginForm, NumbersForm, ProgrammerDayForm, RegistrationForm


def index(request):
    return render(request, 'main/index.html')


@require_http_methods(['GET', 'POST'])
def login(request):
    form = LoginForm(request.POST if request.method == 'POST' else None)
    result = None
    if request.method == 'POST' and form.is_valid():
        result = f'Вітаємо, {form.cleaned_data["username"]}! Рівень доступу: {form.cleaned_data["role"]}.'
    return render(request, 'main/form.html', {
        'form': form, 'title': 'Вхід на сайт', 'description': 'Введіть логін і пароль, щоб перевірити свій рівень доступу.',
        'button': 'Увійти', 'result': result, 'active': 'login',
    })


@require_http_methods(['GET', 'POST'])
def numbers(request):
    form = NumbersForm(request.POST if request.method == 'POST' else None)
    result = None
    if request.method == 'POST' and form.is_valid():
        data = form.cleaned_data
        values = [data['first'], data['second'], data['third']]
        operation = data['operation']
        if operation == 'min':
            value = min(values)
        elif operation == 'max':
            value = max(values)
        else:
            value = sum(values) / 3
        label = dict(form.fields['operation'].choices)[operation]
        result = f'{label}: {value.normalize():f}'
    return render(request, 'main/form.html', {
        'form': form, 'title': 'Три числа', 'description': 'Знайдіть мінімум, максимум або середнє арифметичне.',
        'button': 'Обчислити', 'result': result, 'active': 'numbers',
    })


@require_http_methods(['GET', 'POST'])
def registration(request):
    form = RegistrationForm(request.POST if request.method == 'POST' else None)
    profile = None
    if request.method == 'POST' and form.is_valid():
        data = form.cleaned_data
        profile = [
            ('Ім’я', data['first_name']), ('Прізвище', data['last_name']),
            ('Вік', data['age']), ('Email', data['email']),
            ('Стать', dict(form.fields['gender'].choices)[data['gender']]),
            ('Адреса доставки', data['address']),
            ('Підписка на новини', 'Так' if data['subscribe'] else 'Ні'),
        ]
    return render(request, 'main/form.html', {
        'form': form, 'title': 'Реєстрація в магазині',
        'description': 'Заповніть анкету — після надсилання дані з’являться нижче.',
        'button': 'Надіслати', 'profile': profile, 'active': 'registration',
    })


@require_http_methods(['GET', 'POST'])
def programmer_day(request):
    form = ProgrammerDayForm(request.POST if request.method == 'POST' else None)
    result = None
    if request.method == 'POST' and form.is_valid():
        year = form.cleaned_data['year']
        day = date(year, 1, 1) + timedelta(days=255)
        weekdays = ['понеділок', 'вівторок', 'середа', 'четвер', 'п’ятниця', 'субота', 'неділя']
        result = f'{year}: {day.day} вересня ({weekdays[day.weekday()]}).'
    return render(request, 'main/form.html', {
        'form': form, 'title': 'День програміста',
        'description': 'Дізнайтеся дату 256-го дня року з урахуванням високосних років.',
        'button': 'Знайти дату', 'result': result, 'active': 'programmer_day',
    })
