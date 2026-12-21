import json
from pathlib import Path
from typing import TypedDict

import pytest

from .solution import Solution, SolutionA, SolutionB, SolutionC, SolutionD


class Case(TypedDict):
    squares: list[list[int]]
    expected: float


def _load_cases() -> list[Case]:
    p = Path(__file__).parent / "cases.jsonl"
    with p.open("r", encoding="utf-8") as f:
        return [json.loads(x) for x in f]


@pytest.fixture(params=[SolutionA, SolutionB, SolutionC, SolutionD])
def solution(request: pytest.FixtureRequest) -> Solution:
    return request.param()


@pytest.mark.parametrize("case", _load_cases())
def test_separate_squares(solution: Solution, case: Case) -> None:
    assert solution.separate_squares(case["squares"]) == pytest.approx(case["expected"], abs=1e-5)
