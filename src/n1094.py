from abc import ABC, abstractmethod
from collections import defaultdict
from itertools import accumulate
from typing import override


class Solution(ABC):
    @abstractmethod
    def car_pooling(self, trips: list[list[int]], capacity: int) -> bool:
        pass


class SolutionA(Solution):
    """
    暴力解
    """

    @override
    def car_pooling(self, trips: list[list[int]], capacity: int) -> bool:
        cnt = defaultdict(int)
        for x, f, t in trips:
            # 注意：到达 t 时这批人都下车了，所以区间范围是 [f, t - 1]
            for i in range(f, t):
                cnt[i] += x
                if cnt[i] > capacity:
                    return False
        return True


class SolutionB(Solution):
    """
    差分数组
    """

    @override
    def car_pooling(self, trips: list[list[int]], capacity: int) -> bool:
        d = [0] * 1001
        for x, f, t in trips:
            d[f] += x
            d[t] -= x
        return all(x <= capacity for x in accumulate(d))


class SolutionC(Solution):
    """
    差分数组
    """

    @override
    def car_pooling(self, trips: list[list[int]], capacity: int) -> bool:
        d = defaultdict(int)
        for x, f, t in trips:
            d[f] += x
            d[t] -= x
        s = 0
        for k in sorted(d):
            s += d[k]
            if s > capacity:
                return False
        return True
