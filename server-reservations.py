# You need a build server on certain days of the year, given as a sorted list of day numbers. There are three kinds of reservation:

# Reservation	Covers	Cost
# 1-day	the day you buy it	costs[0]
# 3-day	that day plus the next 2	costs[1]
# 7-day	that day plus the next 6	costs[2]
# A reservation bought on day d covers days d through d + length - 1, whether or not you need all of them.

# Write min_cost(days: list[int], costs: list[int]) -> int to return the cheapest way to cover every day in days.

from functools import cache


def min_cost(days: list[int], costs: list[int]) -> int:
    LENGTHS = [1, 3, 7]
    n = len(days)

    @cache
    def best(i: int) -> int:
        if i == n:
            return 0
        cheapest = float('inf')
        for cost, length in zip(costs, LENGTHS):
            covered_until = days[i] + length - 1
            j = i
            while j < n and days[j] <= covered_until:
                j += 1
            cheapest = min(cheapest, cost + best(j))

        return cheapest

    return best(0)

RUN_TESTS = 1

def tests():
    assert min_cost([], [2, 5, 10]) == 0
    assert min_cost([1], [2, 5, 10]) == 2
    assert min_cost([1, 2, 3], [2, 5, 10]) == 5                  # one 3-day beats three 1-days
    assert min_cost([1, 2, 3, 4], [2, 5, 10]) == 7               # 3-day + 1-day
    assert min_cost([1, 2, 3, 4, 5, 6, 7], [2, 5, 10]) == 10     # one 7-day
    assert min_cost([1, 5, 9], [2, 5, 10]) == 6                  # spread out, so 1-days win
    assert min_cost([1, 3, 8, 9, 10], [3, 7, 15]) == 13
    assert min_cost([1, 4, 6, 7, 8, 20], [2, 7, 15]) == 12
    assert min_cost(list(range(1, 11)), [1, 10, 20]) == 10       # long passes aren't always better

if RUN_TESTS:
    tests()
