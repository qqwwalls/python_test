import json
import logging
from time import perf_counter

from django.conf import settings


logger = logging.getLogger("main.requests")


class LoggingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start = perf_counter()
        cookies = {
            name: value for name, value in request.COOKIES.items()
            if name not in (settings.CSRF_COOKIE_NAME, "csrftoken", "csrf")
        }
        try:
            return self.get_response(request)
        finally:
            data = {
                "method": request.method,
                "url": request.get_full_path(),
                "duration_seconds": round(perf_counter() - start, 6),
            }
            if cookies:
                data["cookies"] = cookies
            logger.info(json.dumps(data, ensure_ascii=False))
