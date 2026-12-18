import io
import json

import pytest

from sources.screeners.stock_analysis_screener import catalog
from sources.screeners.stock_analysis_screener.catalog import (
    DataPoint,
    parse_column_meta,
    parse_universe_count,
)


def make_column_meta():
    # Live shape of /_api/endpoints/screener/column-meta?type=stocks: plain JSON,
    # `modal` is the selectable catalog (proOnly present only when true).
    return {
        "status": 200,
        "data": {
            "map": {"no": {"id": "no", "name": "No.", "sortable": False}},
            "modal": [
                {"name": "Market Cap", "id": "marketCap", "cat": "Valuation & Ratios"},
                {
                    "name": "Altman Z-Score",
                    "id": "zScore",
                    "cat": "Valuation & Ratios",
                    "proOnly": True,
                },
            ],
            "categories": ["Valuation & Ratios"],
        },
    }


def make_page_raw():
    # Minimal devalue payload of /stocks/screener/__data.json as served since
    # the catalog moved out: the screener node keeps `count` but no `dataPoints`.
    pool = [
        {"count": 1, "data": 2, "perPage": 3},  # 0: top
        5560,  # 1: count
        [],  # 2: data (first page of rows, unused)
        20,  # 3: perPage
    ]
    return {
        "nodes": [
            {"type": "data", "data": [{"theme": 1}, "dark"]},
            {"type": "data", "data": pool},
        ]
    }


def test_parse_column_meta_returns_points():
    assert parse_column_meta(make_column_meta()) == [
        DataPoint("marketCap", "Market Cap", "Valuation & Ratios", False),
        DataPoint("zScore", "Altman Z-Score", "Valuation & Ratios", True),
    ]


@pytest.mark.parametrize("raw", [{}, {"data": {}}, {"data": {"modal": {}}}, {"data": []}])
def test_parse_column_meta_raises_when_modal_missing(raw):
    with pytest.raises(ValueError):
        parse_column_meta(raw)


def test_parse_universe_count_reads_screener_node():
    assert parse_universe_count(make_page_raw()) == 5560


def test_parse_universe_count_raises_when_missing():
    with pytest.raises(ValueError):
        parse_universe_count({"nodes": [{"type": "data", "data": [{"theme": 1}, "dark"]}]})


@pytest.mark.parametrize(
    ("type_", "meta_type", "page"),
    [("s", "stocks", "/stocks/screener/"), ("e", "etf", "/etf/screener/")],
)
def test_fetch_catalog_reads_the_requested_types_catalog(type_, meta_type, page):
    # Each screener type has its own catalog with different data-point ids;
    # fetching the stocks catalog for an ETF run silently sends wrong ids.
    # column-meta names the types `stocks`/`etf`, not the data-points API's s/e.
    urls = []

    def fake_urlopen(req, timeout=None):
        urls.append(req.full_url)
        body = make_column_meta() if "column-meta" in req.full_url else make_page_raw()
        return io.BytesIO(json.dumps(body).encode())

    points, count = catalog.fetch_catalog(type_, urlopen=fake_urlopen)

    assert [p.id for p in points] == ["marketCap", "zScore"]
    assert count == 5560
    assert f"{catalog.META_URL}?type={meta_type}" in urls
    assert f"https://stockanalysis.com{page}__data.json" in urls


def test_route_for_maps_screener_type_to_catalog_route():
    assert catalog.route_for("s") == "/stocks/screener/"
    assert catalog.route_for("e") == "/etf/screener/"


def test_route_for_rejects_unknown_type():
    with pytest.raises(ValueError):
        catalog.route_for("x")


def test_fetch_catalog_rejects_unknown_type_before_any_request():
    def fail_urlopen(req, timeout=None):
        raise AssertionError("no request expected")

    with pytest.raises(ValueError):
        catalog.fetch_catalog("x", urlopen=fail_urlopen)
