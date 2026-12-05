from abc import ABC, abstractmethod
from collections import defaultdict
from itertools import accumulate
from typing import override


class Solution(ABC):
    @abstractmethod
    def maximum_population(self, logs: list[list[int]]) -> int: ...


class SolutionA(Solution):
    @override
    def maximum_population(self, logs: list[list[int]]) -> int:
        cnt = defaultdict(int)
        for b, d in logs:
            for i in range(b, d):
                cnt[i] += 1
        y = m = 0
        for k in sorted(cnt):
            if cnt[k] > m:
                m = cnt[k]
                y = k
        return y


class SolutionB(Solution):
    @override
    def maximum_population(self, logs: list[list[int]]) -> int:
        d = [0] * 101
        for i, j in logs:
            d[i - 1950] += 1
            d[j - 1950] -= 1
        y = mx = 0
        for i, x in enumerate(accumulate(d)):
            if mx < x:
                mx = x
                y = i + 1950
        return y


class SolutionC(Solution):
    @override
    def maximum_population(self, logs: list[list[int]]) -> int:
        d = defaultdict(int)
        for i, j in logs:
            d[i] += 1
            d[j] -= 1
        y = total = mx = 0
        for k in sorted(d):
            total += d[k]
            if mx < total:
                mx = total
                y = k
        return y
