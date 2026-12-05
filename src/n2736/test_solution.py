import copy
import json
from pathlib import Path
from typing import TypedDict

import pytest

from .solution import Solution, SolutionA


class Case(TypedDict):
    nums1: list[int]
    nums2: list[int]
    queries: list[list[int]]
    expected: list[int]


def _load_cases() -> list[Case]:
    p = Path(__file__).parent / "cases.jsonl"
    with p.open("r", encoding="utf-8") as f:
        return [json.loads(x) for x in f]


@pytest.fixture(params=[SolutionA])
def solution(request: pytest.FixtureRequest) -> Solution:
    return request.param()


@pytest.mark.parametrize("case", _load_cases())
def test_maximum_sum_queries(solution: Solution, case: Case):
    case = copy.deepcopy(case)
    assert solution.maximum_sum_queries(case["nums1"], case["nums2"], case["queries"]) == case["expected"]
