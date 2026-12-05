import copy
import json
from pathlib import Path
from typing import TypedDict

import pytest

from .solution import Solution, SolutionA, SolutionB, TreeNode


class Case(TypedDict):
    nums: list[int]
    expected: list[int | None]


def _load_cases() -> list[Case]:
    p = Path(__file__).parent / "cases.jsonl"
    with p.open("r", encoding="utf-8") as f:
        return [json.loads(x) for x in f]


def _tree_to_list(root: TreeNode | None) -> list[int | None]:
    if root is None:
        return []

    result: list[int | None] = []
    queue: list[TreeNode | None] = [root]
    index = 0
    while index < len(queue):
        node = queue[index]
        index += 1
        if node is None:
            result.append(None)
            continue

        result.append(node.val)
        queue.append(node.left)
        queue.append(node.right)

    while result and result[-1] is None:
        result.pop()
    return result


@pytest.fixture(params=[SolutionA, SolutionB])
def solution(request: pytest.FixtureRequest) -> Solution:
    return request.param()


@pytest.mark.parametrize("case", _load_cases())
def test_construct_maximum_binary_tree(solution: Solution, case: Case):
    case = copy.deepcopy(case)
    result = solution.construct_maximum_binary_tree(case["nums"])
    assert _tree_to_list(result) == case["expected"]
