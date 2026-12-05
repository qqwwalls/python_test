# Домашнє завдання 20.5 — форми Django

Виконано всі 4 завдання: вхід, обчислення, реєстрація покупця та день програміста.

## Запуск

Відкрийте папку `forms_site` у VS Code та виконайте:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py runserver 8012
```

Для Windows: `.venv\Scripts\activate`.

Відкрийте http://127.0.0.1:8012/.

## Сторінки

- `/login/` — перевірка демонстраційних облікових записів: `admin` / `Admin12345!` (Адміністратор), `user` / `User12345!` (Користувач). Невірні дані показують помилку. Це навчальна перевірка входу без створення сесії; паролі перевіряються через Django password hashers.
- `/numbers/` — три числа й радіокнопки для мінімуму, максимуму та середнього арифметичного.
- `/registration/` — усі поля з умови, необов’язкова підписка та відформатоване відображення даних. Реєстрація демонстраційна: дані не записуються в БД та нікуди не надсилаються.
- `/programmer-day/` — 256-й день року. Для 2021 року: `13 вересня (понеділок)`. Високосні роки враховано.

Форми та перевірки: `main/forms.py`. Обробка POST: `main/views.py`. Адреси: `main/urls.py`. Шаблони: `main/templates/main/`. CSS: `main/static/main/style.css`.

Усі форми перевіряються на сервері та захищені CSRF. Для запуску БД і міграції не потрібні.

## Перевірка

```bash
python manage.py check
python manage.py test
```

[Умова завдання](https://materials.itstep.org/content/05c0129c-649e-445d-8e6c-0e6a8d81ab74/uk).
