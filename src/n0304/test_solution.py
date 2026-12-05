import copy
import json
from pathlib import Path
from typing import TypedDict

import pytest

from .solution import NumMatrix, NumMatrixA, NumMatrixB


class Case(TypedDict):
    init: list[list[list[int]]]
    operations: list[str]
    arguments: list[list[int]]
    expected: list[int]


def _load_cases() -> list[Case]:
    p = Path(__file__).parent / "cases.jsonl"
    with p.open("r", encoding="utf-8") as f:
        return [json.loads(x) for x in f]


@pytest.fixture(params=[NumMatrixA, NumMatrixB])
def num_matrix_cls(request: pytest.FixtureRequest) -> type[NumMatrix]:
    return request.param


@pytest.mark.parametrize("case", _load_cases())
def test_sum_region(num_matrix_cls: type[NumMatrix], case: Case):
    case = copy.deepcopy(case)
    num_matrix = num_matrix_cls(*case["init"])
    actual = [
        getattr(num_matrix, operation)(*arguments)
        for operation, arguments in zip(case["operations"], case["arguments"])
    ]
    assert actual == case["expected"]
