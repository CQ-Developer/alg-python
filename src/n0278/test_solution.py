import copy
import json
from pathlib import Path
from typing import TypedDict
from unittest.mock import patch

import pytest

from .solution import Solution, SolutionA, SolutionB


class Case(TypedDict):
    n: int
    bad: int
    expected: int


def _load_cases() -> list[Case]:
    p = Path(__file__).parent / "cases.jsonl"
    with p.open("r", encoding="utf-8") as f:
        return [json.loads(x) for x in f]


@pytest.fixture(params=[SolutionA, SolutionB])
def solution(request: pytest.FixtureRequest) -> Solution:
    return request.param()


@pytest.mark.parametrize("case", _load_cases())
def test_first_bad_version(solution: Solution, case: Case):
    case = copy.deepcopy(case)
    with patch("src.n0278.solution.is_bad_version", side_effect=lambda version: version >= case["bad"]):
        assert solution.first_bad_version(case["n"]) == case["expected"]
