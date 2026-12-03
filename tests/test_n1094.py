import json
from pathlib import Path
from typing import TypedDict

import pytest

from src.n1094 import Solution, SolutionA, SolutionB, SolutionC


class Case(TypedDict):
    trips: list[list[int]]
    capacity: int
    expected: bool


def _load_test_cases() -> list[Case]:
    case_file = Path(__file__).parent / "cases" / "n1094.json"
    return json.loads(case_file.read_text(encoding="utf-8"))


@pytest.fixture(params=[SolutionA, SolutionB, SolutionC])
def solution(request: pytest.FixtureRequest) -> Solution:
    return request.param()


@pytest.mark.parametrize("case", _load_test_cases())
def test_car_pooling(solution: Solution, case: Case) -> None:
    assert solution.car_pooling(case["trips"], case["capacity"]) == case["expected"]
