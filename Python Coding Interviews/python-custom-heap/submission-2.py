import heapq
from typing import List


def get_reverse_sorted(nums: List[int]) -> List[int]:
    h=[(-x, x) for x in nums]
    heapq.heapify(h)

    return [heapq.heappop(h)[1] for _ in range(len(h))]

# do not modify below this line
print(get_reverse_sorted([1, 2, 3]))
print(get_reverse_sorted([5, 6, 4, 2, 7, 3, 1]))
print(get_reverse_sorted([5, 6, -4, 2, 4, 7, -3, -1]))
