import copy
import json
from pathlib import Path
from typing import TypedDict

import pytest

from .solution import Solution, SolutionA, SolutionB


class Case(TypedDict):
    nums: list[int]
    x: int
    expected: int


def _load_cases() -> list[Case]:
    p = Path(__file__).parent / "cases.jsonl"
    with p.open("r", encoding="utf-8") as f:
        return [json.loads(x) for x in f]


@pytest.fixture(params=[SolutionA, SolutionB])
def solution(request: pytest.FixtureRequest) -> Solution:
    return request.param()


@pytest.mark.parametrize("case", _load_cases())
def test_count_valid_subarrays(solution: Solution, case: Case):
    case = copy.deepcopy(case)
    assert solution.count_valid_subarrays(case["nums"], case["x"]) == case["expected"]
