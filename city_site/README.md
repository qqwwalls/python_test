# Одеса — сайт міста

Домашнє завдання 20.2 «Фреймворки», частина 2. Виконано всі чотири завдання на Django.

## Запуск

Відкрийте папку `city_site` у VS Code. У терміналі виконайте:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py runserver 8011
```

На Windows для активації використовуйте `.venv\Scripts\activate`.

Відкрийте http://127.0.0.1:8011/.

База даних для цих сторінок не потрібна, тому міграції виконувати не потрібно. Дані зберігаються у `city/data.py`, зображення та CSS — у `city/static/city/`.

## Завдання та адреси

1. Окремі розділи: `/`, `/news`, `/management`, `/facts`, `/contacts`.
2. Довільний шлях усередині розділу відкриває відповідний розділ. Наприклад, `/news/satisfaction`, `/news/angie`, `/news/wildhorses` показують новини. Працюють також `/management/test`, `/facts/test`, `/contacts/test` та адреси зі слешем наприкінці. Невідомий кореневий розділ повертає 404.
3. Історія: `/history`, відомі люди: `/history/people`, історичні фотографії: `/history/photos`. У маршрутах спочатку перевіряються конкретні підрозділи, а потім загальна історія. `/history/people/test` відкриває людей, `/history/photos/test` — фотографії, `/history/test` — загальну історію.
4. Головне меню, посилання на головній та навігація історії поєднують усі сторінки.

`city/urls.py` містить маршрути, `city/views.py` — функції відображення сторінок. У `city/templates/city/` розташовані шаблони зі спільним `layout.html`.

## Перевірка

```bash
python manage.py check
python manage.py test
```

## Джерела

- [Умова домашнього завдання](https://materials.itstep.org/content/f2de015e-1534-423c-8492-327f1e003a12/uk).
- [ЮНЕСКО: історичний центр Одеси](https://whc.unesco.org/en/list/1703/).
- [Одеська ОДА: представлення міської військової адміністрації, 16.10.2025](https://oda.od.gov.ua/ua/news/v-odesi-predstavili-sergiya-lisaka-nachalnika-novoutvorenoyi-miskoyi-vijskovoyi-administracziyi).
- [Міський довідник із контактами](https://omr.gov.ua/Files/2025/SOC_ZAHIST/dovidnuk_VPO_24_04_2025.pdf).
- [МВС: служба 112](https://mvs.gov.ua/mvs-specprojekti/sluzba-112-usi-ekstreni-sluzbi-za-jedinim-nomerom).
- Біографічні джерела наведено на сторінці відомих людей. Новини та інформація про керівництво мають дати й посилання на першоджерела.
- Архівні листівки: [Аркадія](https://commons.wikimedia.org/wiki/File:CP_Odessa_Arcadia_C1900_1.JPG), [маяк](https://commons.wikimedia.org/wiki/File:Odessa_Lighthouse2.jpg), [собор](https://commons.wikimedia.org/wiki/File:Odessa_old_CP_Dome_Cathedrale.jpg). Усі три зображення мають статус Public domain. Авторство й джерела вказані під фотографіями.

Це навчальний неофіційний довідник, а не чинний інформаційний портал органів влади.
