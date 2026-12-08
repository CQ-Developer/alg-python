from abc import ABC, abstractmethod
from itertools import accumulate
from typing import override


class Solution(ABC):
    @abstractmethod
    def corp_flight_bookings(self, bookings: list[list[int]], n: int) -> list[int]: ...


class SolutionA(Solution):
    """
    超时：暴力解
    """

    @override
    def corp_flight_bookings(self, bookings: list[list[int]], n: int) -> list[int]:
        ans = [0] * n
        for i, j, x in bookings:
            for p in range(i - 1, j):
                ans[p] += x
        return ans


class SolutionB(Solution):
    """
    差分数组
    """

    @override
    def corp_flight_bookings(self, bookings: list[list[int]], n: int) -> list[int]:
        d = [0] * (n + 1)
        for i, j, x in bookings:
            d[i - 1] += x
            d[j] -= x
        return [x for x in accumulate(d[:n])]
