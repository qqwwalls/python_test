Практика Django та Django REST Framework.

Моделі Product і Category зареєстровані в адмінці. Категорію з товарами не можна видалити завдяки models.PROTECT.

Запуск із цієї папки:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver 127.0.0.1:8002
```

Адмінка: http://127.0.0.1:8002/admin/

API товарів: http://127.0.0.1:8002/api/products/

GET повертає список товарів. POST приймає name, price та category, створює товар і повертає 201. Некоректні дані повертають 400 з помилками валідації.
