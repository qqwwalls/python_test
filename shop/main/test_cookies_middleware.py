import json
import logging
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from django.http import HttpResponse
from django.test import Client, RequestFactory, SimpleTestCase, override_settings

from .middleware import LoggingMiddleware


class VisitCookieTests(SimpleTestCase):
    def test_first_visit_sets_cookie(self):
        response = self.client.get("/")
        self.assertContains(response, "Вітаємо! Це ваш перший візит")
        self.assertEqual(response.context["previous_visits"], 0)
        cookie = response.cookies["visits"]
        self.assertEqual(cookie.value, "1")
        self.assertEqual(cookie["max-age"], 365 * 24 * 60 * 60)
        self.assertEqual(cookie["path"], "/")
        self.assertTrue(cookie["httponly"])
        self.assertEqual(cookie["samesite"], "Lax")

    def test_repeat_visits_show_previous_count(self):
        for previous in range(3):
            response = self.client.get("/")
            self.assertEqual(response.context["previous_visits"], previous)
            self.assertEqual(response.cookies["visits"].value, str(previous + 1))
            if previous:
                self.assertContains(response, "Кількість ваших попередніх відвідувань:")
                self.assertContains(response, f"<strong>{previous}</strong>")
                self.assertNotContains(response, "Це ваш перший візит")

    def test_existing_count_is_read_from_cookie(self):
        self.client.cookies["visits"] = "37"
        response = self.client.get("/")
        self.assertEqual(response.context["previous_visits"], 37)
        self.assertEqual(response.cookies["visits"].value, "38")

    def test_invalid_cookie_is_reset(self):
        for value in ("invalid", "", "-3", "1.5", "9" * 4500):
            with self.subTest(value=value[:20]):
                self.client.cookies["visits"] = value
                response = self.client.get("/")
                self.assertContains(response, "Вітаємо! Це ваш перший візит")
                self.assertEqual(response.cookies["visits"].value, "1")

    def test_other_pages_and_head_do_not_increase_count(self):
        self.client.cookies["visits"] = "7"
        for path in ("/about", "/registration/", "/cards/add/"):
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertNotIn("visits", response.cookies)
        response = self.client.head("/")
        self.assertNotIn("visits", response.cookies)
        self.assertEqual(self.client.cookies["visits"].value, "7")

    def test_visitors_have_independent_counts(self):
        self.client.get("/")
        self.client.get("/")
        response = Client().get("/")
        self.assertEqual(response.context["previous_visits"], 0)
        self.assertEqual(response.cookies["visits"].value, "1")

    def test_https_cookie_is_secure(self):
        response = self.client.get("/", secure=True)
        self.assertTrue(response.cookies["visits"]["secure"])


class LoggingMiddlewareTests(SimpleTestCase):
    def setUp(self):
        self.factory = RequestFactory()

    def test_method_url_duration_and_cookies_are_logged(self):
        request = self.factory.get("/?page=2")
        request.COOKIES = {"visits": "4", "language": "uk", "csrftoken": "csrf-secret"}
        response = HttpResponse("ok")
        middleware = LoggingMiddleware(lambda request: response)
        with patch("main.middleware.perf_counter", side_effect=[10, 10.25]):
            with self.assertLogs("main.requests", level="INFO") as output:
                self.assertIs(middleware(request), response)
        self.assertEqual(len(output.records), 1)
        data = json.loads(output.records[0].getMessage())
        self.assertEqual(data["method"], "GET")
        self.assertEqual(data["url"], "/?page=2")
        self.assertEqual(data["duration_seconds"], 0.25)
        self.assertEqual(data["cookies"], {"visits": "4", "language": "uk"})
        self.assertNotIn("csrf-secret", output.records[0].getMessage())
        self.assertEqual(request.COOKIES["csrftoken"], "csrf-secret")

    @override_settings(CSRF_COOKIE_NAME="custom_csrf")
    def test_custom_csrf_cookie_is_also_excluded(self):
        request = self.factory.get("/")
        request.COOKIES = {"custom_csrf": "secret", "csrftoken": "default", "csrf": "other"}
        with self.assertLogs("main.requests", level="INFO") as output:
            LoggingMiddleware(lambda request: HttpResponse())(request)
        self.assertNotIn("cookies", json.loads(output.records[0].getMessage()))

    def test_request_without_cookies_is_logged(self):
        with self.assertLogs("main.requests", level="INFO") as output:
            LoggingMiddleware(lambda request: HttpResponse())(self.factory.get("/about"))
        data = json.loads(output.records[0].getMessage())
        self.assertEqual(data["url"], "/about")
        self.assertNotIn("cookies", data)

    def test_different_http_methods_are_logged(self):
        for method in ("GET", "POST", "PUT", "DELETE", "HEAD"):
            with self.subTest(method=method):
                request = self.factory.generic(method, "/example/")
                with self.assertLogs("main.requests", level="INFO") as output:
                    LoggingMiddleware(lambda request: HttpResponse(status=404))(request)
                self.assertEqual(json.loads(output.records[0].getMessage())["method"], method)

    def test_failed_request_is_logged_and_exception_is_preserved(self):
        def fail(request):
            raise RuntimeError("Request failed")

        with self.assertLogs("main.requests", level="INFO") as output:
            with self.assertRaisesRegex(RuntimeError, "Request failed"):
                LoggingMiddleware(fail)(self.factory.get("/failure/"))
        self.assertEqual(json.loads(output.records[0].getMessage())["url"], "/failure/")

    def test_cookie_data_is_saved_to_file_and_console(self):
        request = self.factory.get("/")
        request.COOKIES = {"language": "українська", "csrftoken": "csrf-secret"}
        console = StringIO()
        with TemporaryDirectory() as directory:
            path = Path(directory) / "requests.jsonl"
            logger = logging.Logger("test.requests")
            file_handler = logging.FileHandler(path, encoding="utf-8")
            logger.addHandler(file_handler)
            logger.addHandler(logging.StreamHandler(console))
            try:
                with patch("main.middleware.logger", logger):
                    LoggingMiddleware(lambda request: HttpResponse())(request)
            finally:
                file_handler.close()
            saved = path.read_text(encoding="utf-8")
        self.assertEqual(saved, console.getvalue())
        self.assertEqual(json.loads(saved)["cookies"], {"language": "українська"})
        self.assertNotIn("csrf-secret", saved)

    def test_not_found_and_csrf_rejections_pass_through_middleware(self):
        client = Client(enforce_csrf_checks=True)
        with self.assertLogs("main.requests", level="INFO") as output:
            self.assertEqual(client.get("/does-not-exist/").status_code, 404)
            self.assertEqual(client.post("/registration/", {}).status_code, 403)
        entries = [json.loads(record.getMessage()) for record in output.records]
        self.assertEqual([(item["method"], item["url"]) for item in entries],
                         [("GET", "/does-not-exist/"), ("POST", "/registration/")])
