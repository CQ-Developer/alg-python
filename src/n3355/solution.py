from abc import ABC, abstractmethod
from itertools import accumulate
from typing import override


class Solution(ABC):
    @abstractmethod
    def is_zero_array(self, nums: list[int], queries: list[list[int]]) -> bool: ...


class SolutionA(Solution):
    """暴力解：超时"""

    @override
    def is_zero_array(self, nums: list[int], queries: list[list[int]]) -> bool:
        for l, r in queries:
            for i in range(l, r + 1):
                nums[i] -= 1
        return all(x <= 0 for x in nums)


class SolutionB(Solution):
    """差分数组"""

    @override
    def is_zero_array(self, nums: list[int], queries: list[list[int]]) -> bool:
        n = len(nums)
        d = [0] * (n + 1)
        for l, r in queries:
            d[l] += 1
            d[r + 1] -= 1
        for x, y in zip(nums, accumulate(d)):
            if x > y:
                return False
        return True
