import json
import uuid

from django.contrib import messages
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods

from .forms import CardForm, RegistrationForm
from .models import Card


@require_http_methods(["GET"])
def cards(request):
    return render(request, "main/cards.html", {"cards": Card.objects.order_by("-created_at", "-pk")})


@require_http_methods(["GET", "POST"])
def create_card(request):
    form = CardForm(request.POST, request.FILES) if request.method == "POST" else CardForm()
    if request.method == "POST" and form.is_valid():
        image = form.cleaned_data["image"]
        image.name = f"{uuid.uuid4().hex}.{image.image.format.lower()}"
        card = Card.objects.create(**form.cleaned_data)
        messages.success(request, f"Картку «{card.title}» успішно додано.")
        return redirect("cards")
    return render(request, "main/create_card.html", {"form": form})


@require_http_methods(["GET", "HEAD"])
def home(request):
    try:
        previous_visits = max(0, int(request.COOKIES.get("visits", "0")))
    except ValueError:
        previous_visits = 0
    technologies = [
        {
            'title': 'Python',
            'category': 'Мова програмування',
            'text': 'Зрозумілий синтаксис, робота з даними та автоматизація. Основа для перших програм і майбутніх вебпроєктів.',
            'image': 'main/images/python.png',
            'url': 'https://docs.python.org/3/',
            'theme': 'image-python',
        },
        {
            'title': 'Django',
            'category': 'Вебфреймворк',
            'text': 'Маршрути, шаблони та робота з базою даних. Усе необхідне, щоб перетворити ідею на повноцінний вебсайт.',
            'image': 'main/images/django.png',
            'url': 'https://docs.djangoproject.com/en/6.1/',
            'theme': 'image-django',
        },
        {
            'title': 'Flask',
            'category': 'Мікрофреймворк',
            'text': 'Невеликий старт для власного застосунку. Створюй сторінки, описуй маршрути та розширюй проєкт у своєму темпі.',
            'image': 'main/images/flask.svg',
            'url': 'https://flask.palletsprojects.com/en/stable/',
            'theme': 'image-flask',
        },
    ]
    response = render(request, 'main/index.html', {
        'technologies': technologies,
        'previous_visits': previous_visits,
    })
    if request.method == "GET":
        response.set_cookie(
            "visits", previous_visits + 1, max_age=365 * 24 * 60 * 60,
            httponly=True, samesite="Lax", secure=request.is_secure(),
        )
    return response


def about(request):
    return render(request, 'main/about.html')


@require_http_methods(["GET", "POST"])
def registration(request):
    if request.method == "POST":
        if request.content_type != "application/json":
            return JsonResponse({"error": "Потрібно надіслати дані у форматі JSON."}, status=415)
        try:
            data = json.loads(request.body)
        except (json.JSONDecodeError, UnicodeDecodeError):
            return JsonResponse({"error": "Некоректний JSON."}, status=400)
        if not isinstance(data, dict):
            return JsonResponse({"error": "Очікується JSON-об'єкт."}, status=400)
        form = RegistrationForm(data)
        if not form.is_valid():
            return JsonResponse({"errors": form.errors}, status=400)
        log_data = form.cleaned_data.copy()
        for field in ("password", "password_confirm"):
            log_data[field] = "********"
        print(json.dumps(log_data, ensure_ascii=False), flush=True)
        return JsonResponse({"message": "Дані реєстрації отримано."})
    return render(request, "main/registration.html", {"form": RegistrationForm()})
