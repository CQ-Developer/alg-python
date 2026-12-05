import copy
import json
from pathlib import Path
from typing import TypedDict

import pytest

from .solution import Solution, SolutionA


class Case(TypedDict):
    nums: list[int]
    index_difference: int
    value_difference: int
    expected: list[int]


def _load_cases() -> list[Case]:
    p = Path(__file__).parent / "cases.jsonl"
    with p.open("r", encoding="utf-8") as f:
        return [json.loads(x) for x in f]


@pytest.fixture(params=[SolutionA])
def solution(request: pytest.FixtureRequest) -> Solution:
    return request.param()


@pytest.mark.parametrize("case", _load_cases())
def test_find_indices(solution: Solution, case: Case):
    case = copy.deepcopy(case)
    assert solution.find_indices(case["nums"], case["index_difference"], case["value_difference"]) == case["expected"]
