import copy
import json
from pathlib import Path
from typing import TypedDict
from unittest.mock import patch

import pytest

from .solution import Solution, SolutionA


class Case(TypedDict):
    n: int
    pick: int
    expected: int


def _load_cases() -> list[Case]:
    p = Path(__file__).parent / "cases.jsonl"
    with p.open("r", encoding="utf-8") as f:
        return [json.loads(x) for x in f]


@pytest.fixture(params=[SolutionA])
def solution(request: pytest.FixtureRequest) -> Solution:
    return request.param()


@pytest.mark.parametrize("case", _load_cases())
def test_guess_number(solution: Solution, case: Case):
    case = copy.deepcopy(case)
    pick = case["pick"]

    def guess(num: int) -> int:
        if num > pick:
            return -1
        if num < pick:
            return 1
        return 0

    with patch("src.n0374.solution.guess", side_effect=guess):
        assert solution.guess_number(case["n"]) == case["expected"]
