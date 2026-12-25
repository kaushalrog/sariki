import json
from pathlib import Path
from threading import Lock
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data"
RESULTS_DIR = ROOT / "results"
RATINGS_FILE = RESULTS_DIR / "ratings.jsonl"
 _lock = Lock()


def _load_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def load_cases() -> list[dict[str, Any]]:
    path = DATA_DIR / "test_cases.jsonl"
    return _load_jsonl(path)


def save_rating(row: dict[str, Any]) -> None:
    if row.get("run_id") and find_rating(row["run_id"]):
        raise ValueError("run_id already exists")
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    with _lock, RATINGS_FILE.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(row, ensure_ascii=False, default=str) + "\n")


def load_ratings() -> list[dict[str, Any]]:
    return _load_jsonl(RATINGS_FILE)


def find_rating(run_id: str) -> dict[str, Any] | None:
    return next((row for row in load_ratings() if row.get("run_id") == run_id), None)
