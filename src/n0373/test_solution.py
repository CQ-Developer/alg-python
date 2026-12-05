import copy
import json
from pathlib import Path
from typing import TypedDict

import pytest

from .solution import Solution, SolutionA, SolutionB


class Case(TypedDict):
    nums1: list[int]
    nums2: list[int]
    k: int
    expected: list[list[int]]


def _load_cases() -> list[Case]:
    p = Path(__file__).parent / "cases.jsonl"
    with p.open("r", encoding="utf-8") as f:
        return [json.loads(x) for x in f]


@pytest.fixture(params=[SolutionA, SolutionB])
def solution(request: pytest.FixtureRequest) -> Solution:
    return request.param()


@pytest.mark.parametrize("case", _load_cases())
def test_k_smallest_pairs(solution: Solution, case: Case):
    case = copy.deepcopy(case)
    assert solution.kSmallestPairs(case["nums1"], case["nums2"], case["k"]) == case["expected"]
