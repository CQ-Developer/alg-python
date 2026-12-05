import copy
import json
from pathlib import Path
from typing import TypedDict

import pytest

from .solution import Solution, SolutionA, SolutionB, SolutionC


class Case(TypedDict):
    nums: list[int]
    m: int
    k: int
    expected: int


def _load_cases() -> list[Case]:
    p = Path(__file__).parent / "cases.jsonl"
    with p.open("r", encoding="utf-8") as f:
        return [json.loads(x) for x in f]


@pytest.fixture(params=[SolutionA, SolutionB, SolutionC])
def solution(request: pytest.FixtureRequest) -> Solution:
    return request.param()


@pytest.mark.parametrize("case", _load_cases())
def test_count_interesting_subarrays(solution: Solution, case: Case):
    case = copy.deepcopy(case)
    assert solution.count_interesting_subarrays(case["nums"], case["m"], case["k"]) == case["expected"]
