from pathlib import Path
import requests

from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_protect

from .cache import DailyFileCache
from .clients import MaxiMasterClient
from .services import ShippingQuoteService


def _service() -> ShippingQuoteService:
    cache_file = Path(settings.BASE_DIR) / "shipquote_cities.cache.json"
    return ShippingQuoteService(
        client=MaxiMasterClient(),
        cities_cache=DailyFileCache(cache_file),
    )


def page(request):
    svc = _service()
    err = None
    try:
        cities = svc.get_cities()
    except Exception as e:
        cities = []
        err = str(e)

    return render(request, "shipquote/page.html", {
        "cities": cities,
        "default_city": "Москва",
        "cities_error": err,
    })


@require_POST
@csrf_protect
def api_quote(request):
    city = (request.POST.get("city") or "").strip()
    weight_raw = (request.POST.get("weight") or "").strip()

    if not city:
        return JsonResponse({"ok": False, "error": "Выберите город."})

    try:
        weight = int(weight_raw)
    except ValueError:
        return JsonResponse({"ok": False, "error": "Вес должен быть целым числом (кг)."})

    if weight <= 0:
        return JsonResponse({"ok": False, "error": "Вес должен быть больше 0."})

    svc = _service()
    try:
        ok, payload = svc.quote(city=city, weight=weight)
    except requests.RequestException:
        return JsonResponse({"ok": False, "error": "Сервис недоступен. Повторите позже."})
    except Exception:
        return JsonResponse({"ok": False, "error": "Неожиданная ошибка обработки ответа сервиса."})

    return JsonResponse({"ok": ok, **payload})
