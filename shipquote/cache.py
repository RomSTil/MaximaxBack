import json
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any

@dataclass(frozen=True)
class DailyFileCache:
    path: Path

    def is_fresh_today(self) -> bool:
        if not self.path.exists():
            return False
        return date.fromtimestamp(self.path.stat().st_mtime) == date.today()

    def read_json(self) -> Any:
        return json.loads(self.path.read_text(encoding="utf-8"))

    def write_json(self, data: Any) -> None:
        self.path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
