import json
from pathlib import Path
from typing import TypedDict

import pytest

from .solution import Solution, SolutionA, SolutionB


class Case(TypedDict):
    ranges: list[list[int]]
    left: int
    right: int
    expected: bool


def _load_cases() -> list[Case]:
    case_file = Path(__file__).parent / "cases.json"
    return json.loads(case_file.read_text("utf-8"))


@pytest.fixture(params=[SolutionA, SolutionB])
def solution(request: pytest.FixtureRequest) -> Solution:
    return request.param()


@pytest.mark.parametrize("case", _load_cases())
def test_is_covered(solution: Solution, case: Case) -> None:
    assert solution.is_covered(case["ranges"], case["left"], case["right"]) == case["expected"]
