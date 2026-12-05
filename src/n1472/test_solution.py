import copy
import json
from pathlib import Path
from typing import TypedDict

import pytest

from .solution import BrowserHistory


class Case(TypedDict):
    init: list[str]
    operations: list[str]
    arguments: list[list[int] | list[str]]
    expected: list[str | None]


def _load_cases() -> list[Case]:
    p = Path(__file__).parent / "cases.jsonl"
    with p.open("r", encoding="utf-8") as f:
        return [json.loads(x) for x in f]


@pytest.mark.parametrize("case", _load_cases())
def test_browser_history(case: Case):
    case = copy.deepcopy(case)
    browser_history = BrowserHistory(*case["init"])
    actual = [
        getattr(browser_history, operation)(*arguments)
        for operation, arguments in zip(case["operations"], case["arguments"])
    ]
    assert actual == case["expected"]
