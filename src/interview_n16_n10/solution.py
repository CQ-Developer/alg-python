from abc import ABC, abstractmethod
from collections import defaultdict
from itertools import accumulate
from typing import override


class Solution(ABC):
    @abstractmethod
    def max_alive_year(self, birth: list[int], death: list[int]) -> int: ...


class SolutionA(Solution):
    @override
    def max_alive_year(self, birth: list[int], death: list[int]) -> int:
        d = [0] * 102
        for i, j in zip(birth, death):
            d[i - 1900] += 1
            d[j - 1900 + 1] -= 1
        y = mx = 0
        for i, x in enumerate(accumulate(d)):
            if mx < x:
                mx = x
                y = i + 1900
        return y


class SolutionB(Solution):
    @override
    def max_alive_year(self, birth: list[int], death: list[int]) -> int:
        d = defaultdict(int)
        for i, j in zip(birth, death):
            d[i] += 1
            d[j + 1] -= 1
        s = y = x = 0
        for k in sorted(d):
            s += d[k]
            if x < s:
                x = s
                y = k
        return y
