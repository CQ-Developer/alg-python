from abc import ABC, abstractmethod
from collections import defaultdict
from itertools import accumulate
from typing import override


class Solution(ABC):
    @abstractmethod
    def is_covered(self, ranges: list[list[int]], left: int, right: int) -> bool:
        pass


class SolutionA(Solution):
    @override
    def is_covered(self, ranges: list[list[int]], left: int, right: int) -> bool:
        cnt = defaultdict(int)
        for s, e in ranges:
            for i in range(s, e + 1):
                cnt[i] += 1
        return all(cnt[i] for i in range(left, right + 1))


class SolutionB(Solution):
    @override
    def is_covered(self, ranges: list[list[int]], left: int, right: int) -> bool:
        d = [0] * 52
        for s, e in ranges:
            d[s] += 1
            d[e + 1] -= 1
        return all([x for x in accumulate(d)][left : right + 1])
