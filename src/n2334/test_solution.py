import copy
import json
from pathlib import Path
from typing import TypedDict

import pytest

from .solution import Solution, SolutionA


class Case(TypedDict):
    nums: list[int]
    threshold: int
    expected_any: list[int]


def _load_cases() -> list[Case]:
    p = Path(__file__).parent / "cases.jsonl"
    with p.open("r", encoding="utf-8") as f:
        return [json.loads(x) for x in f]


@pytest.fixture(params=[SolutionA])
def solution(request: pytest.FixtureRequest) -> Solution:
    return request.param()


@pytest.mark.parametrize("case", _load_cases())
def test_valid_subarray_size(solution: Solution, case: Case):
    case = copy.deepcopy(case)
    result = solution.valid_subarray_size(case["nums"], case["threshold"])
    assert result in case["expected_any"]
