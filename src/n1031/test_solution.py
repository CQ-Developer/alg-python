import copy
import json
from pathlib import Path
from typing import TypedDict

import pytest

from .solution import Solution, SolutionA, SolutionB


class Case(TypedDict):
    nums: list[int]
    first_len: int
    second_len: int
    expected: int


def _load_cases() -> list[Case]:
    p = Path(__file__).parent / "cases.jsonl"
    with p.open("r", encoding="utf-8") as f:
        return [json.loads(x) for x in f]


@pytest.fixture(params=[SolutionA, SolutionB])
def solution(request: pytest.FixtureRequest) -> Solution:
    return request.param()


@pytest.mark.parametrize("case", _load_cases())
def test_max_sum_two_no_overlap(solution: Solution, case: Case):
    case = copy.deepcopy(case)
    assert solution.max_sum_two_no_overlap(case["nums"], case["first_len"], case["second_len"]) == case["expected"]
