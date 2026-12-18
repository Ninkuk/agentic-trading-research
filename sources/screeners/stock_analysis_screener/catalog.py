import json
import urllib.parse
import urllib.request
from dataclasses import dataclass

from sources.common.http_client import DEFAULT_UA
from sources.screeners.stock_analysis_screener import probe

# Each screener type has its own catalog (and its own data-point id set); the
# data-points API's `type` param must always match the catalog the ids came
# from — so the per-type names never leave this module: callers pass `type_`.
TYPE_ROUTES = {
    "s": "/stocks/screener/",
    "e": "/etf/screener/",
}
# column-meta names the types differently from data-points' s/e.
META_TYPES = {
    "s": "stocks",
    "e": "etf",
}
# The site also sends `v=<build hash>`; it only busts caches and is not required.
META_URL = "https://stockanalysis.com/_api/endpoints/screener/column-meta"


def route_for(type_: str) -> str:
    if type_ not in TYPE_ROUTES:
        raise ValueError(f"unknown screener type: {type_!r} (known: {sorted(TYPE_ROUTES)})")
    return TYPE_ROUTES[type_]


@dataclass(frozen=True)
class DataPoint:
    id: str
    name: str
    category: str
    is_pro: bool


def parse_column_meta(raw: dict) -> list[DataPoint]:
    """Decode the column-meta response's ``modal`` list (the selectable catalog)."""
    data = raw.get("data")
    modal = data.get("modal") if isinstance(data, dict) else None
    if not isinstance(modal, list):
        raise ValueError("column-meta payload has no modal list")
    return [
        DataPoint(dp["id"], dp.get("name", ""), dp.get("cat", ""), bool(dp.get("proOnly", False)))
        for dp in modal
        if isinstance(dp, dict) and "id" in dp
    ]


def parse_universe_count(raw: dict) -> int:
    """The screener node's ``count`` from the page's devalue ``__data.json``."""
    for node in probe.decode_nodes(raw):
        if isinstance(node, dict) and isinstance(node.get("count"), int):
            return node["count"]
    raise ValueError("screener count not found in __data.json")


def fetch_column_meta(type_: str, urlopen=urllib.request.urlopen) -> list[DataPoint]:
    url = f"{META_URL}?{urllib.parse.urlencode({'type': META_TYPES[type_]})}"
    req = urllib.request.Request(url, headers=DEFAULT_UA)
    with urlopen(req, timeout=60) as resp:
        return parse_column_meta(json.load(resp))


def fetch_catalog(type_: str = "s", urlopen=urllib.request.urlopen) -> tuple[list[DataPoint], int]:
    """(data_points, universe_count) for one screener type.

    The catalog comes from the column-meta API; the page's ``__data.json``
    stopped carrying ``dataPoints`` but still reports the universe ``count``."""
    route = route_for(type_)
    points = fetch_column_meta(type_, urlopen=urlopen)
    count = parse_universe_count(probe.fetch_data_json(route, urlopen=urlopen))
    return points, count
