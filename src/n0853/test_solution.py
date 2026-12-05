import copy
import json
from pathlib import Path
from typing import TypedDict

import pytest

from .solution import Solution, SolutionA, SolutionB


class Case(TypedDict):
    target: int
    position: list[int]
    speed: list[int]
    expected: int


def _load_cases() -> list[Case]:
    p = Path(__file__).parent / "cases.jsonl"
    with p.open("r", encoding="utf-8") as f:
        return [json.loads(x) for x in f]


@pytest.fixture(params=[SolutionA, SolutionB])
def solution(request: pytest.FixtureRequest) -> Solution:
    return request.param()


@pytest.mark.parametrize("case", _load_cases())
def test_car_fleet(solution: Solution, case: Case):
    case = copy.deepcopy(case)
    assert solution.car_fleet(case["target"], case["position"], case["speed"]) == case["expected"]
