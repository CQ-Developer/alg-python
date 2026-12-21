from abc import ABC, abstractmethod
from bisect import bisect_left
from collections import defaultdict
from itertools import pairwise
from typing import override


class Solution(ABC):
    @abstractmethod
    def separate_squares(self, squares: list[list[int]]) -> float: ...


class SolutionA(Solution):
    """浮点数二分"""

    @override
    def separate_squares(self, squares: list[list[int]]) -> float:
        total_area = sum(l * l for _, _, l in squares)

        def check(y: float) -> bool:
            area = 0
            for _, _y, l in squares:
                if _y < y:
                    area += l * min(y - _y, l)
            return area >= total_area / 2

        left = 0
        right = max(y + l for _, y, l in squares)
        for _ in range((right * 100000).bit_length()):
            mid = (left + right) / 2
            if check(mid):
                right = mid
            else:
                left = mid
        return (left + right) / 2


class SolutionB(Solution):
    """整数二分：把高度放大 M 倍，在整数域上硬二分"""

    @override
    def separate_squares(self, squares: list[list[int]]) -> float:
        M = 100000
        total_area = sum(l * l for _, _, l in squares)

        def check(multi_y: int) -> bool:
            area = 0
            for _, y, l in squares:
                if y * M < multi_y:
                    area += l * min(multi_y - y * M, l * M)
            return area * 2 >= total_area * M

        max_y = max(y + l for _, y, l in squares)
        return bisect_left(range(max_y * M), True, key=check) / M


class SolutionC(Solution):
    """整数二分：不靠放大硬搜，而是扫描到某个高度后，用面积差 / 底边长之和，一步反推出精确切割线位置"""

    @override
    def separate_squares(self, squares: list[list[int]]) -> float:
        def calc_area(y: int) -> int:
            area = 0
            for _, _y, l in squares:
                if _y < y:
                    area += l * min(y - _y, l)
            return area

        total_area = sum(l * l for _, _, l in squares)
        max_y = max(y + l for _, y, l in squares)
        y = bisect_left(range(max_y), total_area, key=lambda y: calc_area(y) * 2)

        area_y = calc_area(y)
        sum_l = area_y - calc_area(y - 1)
        return y - (area_y * 2 - total_area) / (sum_l * 2)


class SolutionD(Solution):
    """差分数组"""

    def separate_squares(self, squares: list[list[int]]) -> float:
        total_area = 0
        diff = defaultdict(int)
        for _, y, l in squares:
            total_area += l * l
            diff[y] += l
            diff[y + l] -= l
        area = sum_l = 0
        for y, y2 in pairwise(sorted(diff)):
            sum_l += diff[y]
            area += sum_l * (y2 - y)
            if area * 2 >= total_area:
                return y2 - (area * 2 - total_area) / (sum_l * 2)
