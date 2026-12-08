# Build Servers
# A CI system gets build jobs. Each job is a pair (start, end), meaning it runs from start up to but not including end. A server runs one job at a time. A job that ends at time t frees its server for another job starting at t.

# Write min_servers(jobs: list[tuple[int, int]]) -> int to return the smallest number of servers that can run all the jobs.

import heapq

def min_servers(lst: list[tuple[int,int]], with_heap: bool = True) -> int:
    result = 0
    working = 0
    ordered = []

    # heap version
    if with_heap:
        end_times = []

        for start, end in sorted(lst):
            if end_times and end_times[0] <= start:
                heapq.heappop(end_times)

            heapq.heappush(end_times, end)

        return len(end_times)

    result = 0
    working = 0
    ordered = []

    for start, end in lst:
        ordered.append((start, 1))
        ordered.append((end, -1))

    ordered.sort()

    for _, delta in ordered:
        working += delta
        result = max(result, working)

    return result

min_servers([(0, 5), (5, 10)])

def tests():
    assert min_servers([]) == 0
    assert min_servers([(0, 5)]) == 1
    assert min_servers([(0, 5), (5, 10)]) == 1            # one ends exactly when the next starts
    assert min_servers([(0, 5), (1, 3), (2, 6)]) == 3     # all three overlap at time 2
    assert min_servers([(1, 4), (2, 5), (7, 9), (3, 6)]) == 3
    assert min_servers([(0, 10), (1, 2), (3, 4), (5, 6)]) == 2


tests()
