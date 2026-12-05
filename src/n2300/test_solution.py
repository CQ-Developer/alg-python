import copy
import json
from pathlib import Path
from typing import TypedDict

import pytest

from .solution import Solution, SolutionA, SolutionB, SolutionC


class Case(TypedDict):
    spells: list[int]
    potions: list[int]
    success: int
    expected: list[int]


def _load_cases() -> list[Case]:
    p = Path(__file__).parent / "cases.jsonl"
    with p.open("r", encoding="utf-8") as f:
        return [json.loads(x) for x in f]


@pytest.fixture(params=[SolutionA, SolutionB, SolutionC])
def solution(request: pytest.FixtureRequest) -> Solution:
    return request.param()


@pytest.mark.parametrize("case", _load_cases())
def test_successful_pairs(solution: Solution, case: Case):
    case = copy.deepcopy(case)
    assert solution.successful_pairs(case["spells"], case["potions"], case["success"]) == case["expected"]
