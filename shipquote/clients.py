from dataclasses import dataclass
import requests

@dataclass(frozen=True)
class MaxiMasterClient:
    base_url: str = "http://exercise.develop.maximaster.ru/service"

    def fetch_cities(self) -> list[str]:
        r = requests.get(f"{self.base_url}/city/", timeout=10)
        r.raise_for_status()
        data = r.json()
        if not isinstance(data, list) or not all(isinstance(x, str) for x in data):
            raise ValueError("Неверный формат городов")
        return data

    def fetch_quote(self, city: str, weight: int) -> dict:
        r = requests.get(
            f"{self.base_url}/delivery/",
            params={"city": city, "weight": weight},
            timeout=10,
        )
        r.raise_for_status()
        data = r.json()
        if not isinstance(data, dict):
            raise ValueError("Неверный формат ответа расчёта")
        return data
