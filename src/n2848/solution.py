from abc import ABC, abstractmethod
from collections import defaultdict
from itertools import accumulate
from typing import override


class Solution(ABC):
    @abstractmethod
    def number_of_points(self, nums: list[list[int]]) -> int:
        pass


class SolutionA(Solution):
    """
    暴力解
    """

    @override
    def number_of_points(self, nums: list[list[int]]) -> int:
        nl = defaultdict(int)
        for f, t in nums:
            for i in range(f, t + 1):
                nl[i] += 1
        return len(nl)


class SolutionB(Solution):
    """
    差分数组
    """

    @override
    def number_of_points(self, nums: list[list[int]]) -> int:
        d = [0] * 102
        for f, t in nums:
            d[f] += 1
            d[t + 1] -= 1
        return sum(x > 0 for x in accumulate(d))
