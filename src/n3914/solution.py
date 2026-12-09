from abc import ABC, abstractmethod
from itertools import pairwise
from typing import override


class Solution(ABC):
    @abstractmethod
    def min_operations(self, nums: list[int]) -> int: ...


class SolutionA(Solution):
    @override
    def min_operations(self, nums: list[int]) -> int:
        return sum(max(0, x - y) for x, y in pairwise(nums))
