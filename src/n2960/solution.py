from abc import ABC, abstractmethod
from typing import override


class Solution(ABC):
    @abstractmethod
    def count_tested_devices(self, battery_percentages: list[int]) -> int: ...


class SolutionA(Solution):
    @override
    def count_tested_devices(self, battery_percentages: list[int]) -> int:
        n = len(battery_percentages)
        ans = 0
        for i, x in enumerate(battery_percentages):
            if x > 0:
                ans += 1
                for j in range(i + 1, n):
                    battery_percentages[j] = max(0, battery_percentages[j] - 1)
        return ans


class SolutionB(Solution):
    @override
    def count_tested_devices(self, battery_percentages: list[int]) -> int:
        n = len(battery_percentages)
        d = [0] * (n + 1)
        ans = dec = 0
        for i, x in enumerate(battery_percentages):
            dec += d[i]
            if x > dec:
                ans += 1
                d[i + 1] += 1
                d[n] -= 1
        return ans


class SolutionC(Solution):
    @override
    def count_tested_devices(self, battery_percentages: list[int]) -> int:
        dec = 0
        for x in battery_percentages:
            if x > dec:
                dec += 1
        return dec
