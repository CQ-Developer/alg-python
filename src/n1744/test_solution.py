import copy
import json
from pathlib import Path
from typing import TypedDict

import pytest

from .solution import Solution, SolutionA


class Case(TypedDict):
    candies_count: list[int]
    queries: list[list[int]]
    expected: list[bool]


def _load_cases() -> list[Case]:
    p = Path(__file__).parent / "cases.jsonl"
    with p.open("r", encoding="utf-8") as f:
        return [json.loads(x) for x in f]


@pytest.fixture(params=[SolutionA])
def solution(request: pytest.FixtureRequest) -> Solution:
    return request.param()


@pytest.mark.parametrize("case", _load_cases())
def test_can_eat(solution: Solution, case: Case):
    case = copy.deepcopy(case)
    assert solution.can_eat(case["candies_count"], case["queries"]) == case["expected"]
