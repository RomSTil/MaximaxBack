from dataclasses import dataclass
from typing import Tuple

from .cache import DailyFileCache
from .clients import MaxiMasterClient

@dataclass(frozen=True)
class ShippingQuoteService:
    client: MaxiMasterClient
    cities_cache: DailyFileCache

    def get_cities(self) -> list[str]:
        if self.cities_cache.is_fresh_today():
            try:
                data = self.cities_cache.read_json()
                if isinstance(data, list) and all(isinstance(x, str) for x in data):
                    return data
            except Exception:
                pass

        cities = self.client.fetch_cities()
        self.cities_cache.write_json(cities)
        return cities

    def quote(self, city: str, weight: int) -> Tuple[bool, dict]:
        """
        Возвращает (ok, payload)
        ok=True -> payload содержит message/price
        ok=False -> payload содержит error
        """
        data = self.client.fetch_quote(city=city, weight=weight)

        status = (data.get("status") or "").lower()
        if status != "ok":
            return False, {"error": data.get("message") or "Ошибка расчёта"}

        return True, {
            "message": data.get("message") or "OK",
            "price": data.get("price", 0),
        }
