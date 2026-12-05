import copy
import json
from pathlib import Path
from typing import Any, TypedDict

import pytest

from .solution import StockSpanner, StockSpannerA


class Case(TypedDict):
    init: list[Any]
    operations: list[str]
    arguments: list[list[int]]
    expected: list[int]


def _load_cases() -> list[Case]:
    p = Path(__file__).parent / "cases.jsonl"
    with p.open("r", encoding="utf-8") as f:
        return [json.loads(x) for x in f]


@pytest.fixture(params=[StockSpannerA])
def stock_spanner_cls(request: pytest.FixtureRequest) -> type[StockSpanner]:
    return request.param


@pytest.mark.parametrize("case", _load_cases())
def test_stock_spanner(stock_spanner_cls: type[StockSpanner], case: Case):
    case = copy.deepcopy(case)
    stock_spanner = stock_spanner_cls(*case["init"])
    actual = [
        getattr(stock_spanner, operation)(*arguments)
        for operation, arguments in zip(case["operations"], case["arguments"])
    ]
    assert actual == case["expected"]
