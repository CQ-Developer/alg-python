import copy
import json
from pathlib import Path
from typing import TypedDict

import pytest

from .solution import NumArray


class Case(TypedDict):
    init: list[list[int]]
    operations: list[str]
    arguments: list[list[int]]
    expected: list[int]


def _load_cases() -> list[Case]:
    p = Path(__file__).parent / "cases.jsonl"
    with p.open("r", encoding="utf-8") as f:
        return [json.loads(x) for x in f]


@pytest.mark.parametrize("case", _load_cases())
def test_num_array(case: Case):
    case = copy.deepcopy(case)
    num_array = NumArray(*case["init"])
    actual = [
        getattr(num_array, operation)(*arguments) for operation, arguments in zip(case["operations"], case["arguments"])
    ]
    assert actual == case["expected"]
