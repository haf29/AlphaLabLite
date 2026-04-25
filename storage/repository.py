import json
import math
import os
import tempfile
from typing import Optional

_STORE_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "store.json")


def _load_unlocked() -> dict:
    if not os.path.exists(_STORE_PATH):
        return {}
    with open(_STORE_PATH) as f:
        return json.load(f)


def _dump_unlocked(data: dict) -> None:
    directory = os.path.dirname(_STORE_PATH)
    os.makedirs(directory, exist_ok=True)

    with tempfile.NamedTemporaryFile(
        "w",
        dir=directory,
        delete=False,
        suffix=".tmp",
    ) as temp_file:
        json.dump(data, temp_file)
        temp_path = temp_file.name

    os.replace(temp_path, _STORE_PATH)


def _serialize_series(series: list[float]) -> list:
    return ["nan" if math.isnan(v) else v for v in series]


def _deserialize_series(raw: list) -> list[float]:
    return [float("nan") if v == "nan" else float(v) for v in raw]


def save(script_id: str, variables: dict[str, list[float]]) -> None:
    store = _load_unlocked()
    store[script_id] = {
        var: _serialize_series(series) for var, series in variables.items()
    }
    _dump_unlocked(store)


def load(script_id: str) -> Optional[dict[str, list[float]]]:
    store = _load_unlocked()
    if script_id not in store:
        return None
    return {
        var: _deserialize_series(raw) for var, raw in store[script_id].items()
    }
