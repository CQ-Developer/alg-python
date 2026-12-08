from abc import ABC, abstractmethod
from itertools import accumulate
from typing import override


class Solution(ABC):
    @abstractmethod
    def min_lights(self, lights: list[int]) -> int: ...


class SolutionA(Solution):
    """超时：暴力解"""

    @override
    def min_lights(self, lights: list[int]) -> int:
        n = len(lights)
        a = [0] * n
        for i, v in enumerate(lights):
            if v == 0:
                continue
            for j in range(max(0, i - v), min(n, i + v + 1)):
                a[j] += 1
        ans = 0
        i = 0
        while i < n:
            if a[i] > 0:
                i += 1
            else:
                j = i + 1
                while j < n and a[j] == 0:
                    j += 1
                ans += (j - i + 2) // 3
                i = j
        return ans


class SolutionB(Solution):
    """差分数组"""

    @override
    def min_lights(self, lights: list[int]) -> int:
        n = len(lights)
        a = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v:
                a[max(0, i - v)] += 1
                a[min(n, i + v + 1)] -= 1
        a = [x for x in accumulate(a)]
        ans = l = 0
        while l < n:
            if a[l] > 0:
                l += 1
            else:
                r = l + 1
                while r < n and a[r] == 0:
                    r += 1
                ans += (r - l + 2) // 3
                l = r
        return ans


class SolutionC(Solution):
    """差分数组"""

    @override
    def min_lights(self, lights: list[int]) -> int:
        n = len(lights)
        d = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v:
                d[max(0, i - v)] += 1
                d[min(n, i + v + 1)] -= 1
        s = a = 0
        for i in range(n):
            s += d[i]
            if s == 0:
                a += 1
                s += 1
                d[min(n, i + 3)] -= 1
        return a
