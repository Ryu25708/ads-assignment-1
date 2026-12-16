from __future__ import annotations


def sum_divisible_in_range(low: int, high: int, k: int) -> int:
    """Return the sum of all integers x in [low, high] divisible by k (k > 0).

    - Return 0 if low > high or if no integer in [low, high] is divisible by k.
    - Must handle negative, zero, and very large ranges (up to 10^12).

    Target Time Complexity: O(1)
    """
    if low > high:
        return 0
    first = -((-low) // k)   # ceil(low / k): smallest multiplier m with m*k >= low
    last = high // k         # floor(high / k): largest multiplier m with m*k <= high
    if first > last:
        return 0
    count = last - first + 1
    # k * (first + (first+1) + ... + last) = k * (first + last) * count / 2
    return k * (first + last) * count // 2


def find_balance_point(weights: list[int]) -> int:
    """Return the smallest index i where the sum of elements to the left of i
    equals the sum of elements to the right of i.

    - The sum of an empty left or right side is 0.
    - Return -1 if no such index exists (including an empty list).
    - Elements may be negative, zero, or positive.

    Examples:
        [1, 7, 3, 6, 5, 6] -> 3  (1+7+3 == 5+6)
        [5, 3, -3]         -> 0  (0 == 3 + (-3))
        [1, 2, 3]          -> -1

    Target Time Complexity: O(n)
    """
    total = sum(weights)
    left = 0
    for i, w in enumerate(weights):
        # right sum = total - left - w
        if left == total - left - w:
            return i
        left += w
    return -1


def has_schedule_conflict(slots: list[tuple[int, int]]) -> bool:
    """Return True if any two half-open time slots [start, end) overlap; False otherwise.

    - Each slot is a tuple (start, end) with start < end.
    - Touching boundaries do NOT overlap: (1, 3) and (3, 5) -> False.
    - Identical or partially overlapping slots DO overlap: (2, 5) and (4, 7) -> True.
    - Empty list or a single slot has no conflict (-> False).

    Target Time Complexity: O(n log n)
    """
    ordered = sorted(slots)  # O(n log n), by start then end
    for prev, cur in zip(ordered, ordered[1:]):
        if cur[0] < prev[1]:  # next starts before previous ends
            return True
    return False