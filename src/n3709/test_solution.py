import copy
import json
from pathlib import Path
from typing import Any, TypedDict

import pytest

from .solution import ExamTracker, ExamTrackerA


class Case(TypedDict):
    init: list[Any]
    operations: list[str]
    arguments: list[list[int]]
    expected: list[int | None]


def _load_cases() -> list[Case]:
    p = Path(__file__).parent / "cases.jsonl"
    with p.open("r", encoding="utf-8") as f:
        return [json.loads(x) for x in f]


@pytest.fixture(params=[ExamTrackerA])
def exam_tracker_cls(request: pytest.FixtureRequest) -> type[ExamTracker]:
    return request.param


@pytest.mark.parametrize("case", _load_cases())
def test_exam_tracker(exam_tracker_cls: type[ExamTracker], case: Case):
    case = copy.deepcopy(case)
    exam_tracker = exam_tracker_cls(*case["init"])
    actual = [
        getattr(exam_tracker, operation)(*arguments)
        for operation, arguments in zip(case["operations"], case["arguments"])
    ]
    assert actual == case["expected"]
