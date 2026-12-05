import copy
import json
from pathlib import Path
from typing import TypedDict

import pytest

from .solution import Solution


class Case(TypedDict):
    nums: list[int]
    maxOperations: int
    expected: int


def _load_cases() -> list[Case]:
    p = Path(__file__).parent / "cases.jsonl"
    with p.open("r", encoding="utf-8") as f:
        return [json.loads(x) for x in f]


@pytest.fixture(params=[Solution])
def solution(request: pytest.FixtureRequest) -> Solution:
    return request.param()


@pytest.mark.parametrize("case", _load_cases())
def test_minimum_size(solution: Solution, case: Case):
    case = copy.deepcopy(case)
    assert solution.minimumSize(case["nums"], case["maxOperations"]) == case["expected"]
