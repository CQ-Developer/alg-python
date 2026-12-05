import copy
import json
from pathlib import Path
from typing import NotRequired, TypedDict

import pytest

from .solution import Solution, SolutionA


class Case(TypedDict):
    nums: list[int]
    expected: NotRequired[int]
    expected_any: NotRequired[list[int]]


def _load_cases() -> list[Case]:
    p = Path(__file__).parent / "cases.jsonl"
    with p.open("r", encoding="utf-8") as f:
        return [json.loads(x) for x in f]


@pytest.fixture(params=[SolutionA])
def solution(request: pytest.FixtureRequest) -> Solution:
    return request.param()


@pytest.mark.parametrize("case", _load_cases())
def test_find_peak_element(solution: Solution, case: Case):
    case = copy.deepcopy(case)
    result = solution.find_peak_element(case["nums"])
    if "expected_any" in case:
        assert result in case["expected_any"]
    else:
        assert result == case["expected"]
