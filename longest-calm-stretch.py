# Longest Calm Stretch
# A monitoring system logs one integer per minute: the number of errors in that minute. A stretch of consecutive minutes counts as calm if it has at most k minutes with errors, meaning minutes where the value is above 0.

# Write longest_calm(errors: list[int], k: int) -> int to return the length of the longest calm stretch.

from collections import deque

def longest_calm(errors: list[int], k: int, using_deque = False) -> int:
    reg = deque([])
    num_errors = 0
    longest = 0

    if using_deque:
        for error in errors:
            reg.append(error)

            if error:
                num_errors += 1

            while num_errors > k:
                if reg.popleft():
                    num_errors -= 1

            longest = max(longest, len(reg))

    else:
        left = 0
        for right, error in enumerate(errors):
            if error:
                num_errors += 1
            while num_errors > k:
                if errors[left]:
                    num_errors -= 1
                left += 1
            longest = max(longest, right - left + 1)

    return longest



RUN_TESTS = True


def tests():
    assert longest_calm([], 1) == 0
    assert longest_calm([0, 0, 0], 0) == 3                  # no errors at all
    assert longest_calm([3, 1, 2], 0) == 0                  # every minute has errors
    assert longest_calm([0, 4, 0, 0, 2, 0], 1) == 4         # [0, 0, 2, 0]
    assert longest_calm([0, 4, 0, 0, 2, 0], 2) == 6         # the whole list
    assert longest_calm([1, 0, 1, 0, 0, 1, 0, 1], 1) == 4   # [0, 0, 1, 0]
    assert longest_calm([5, 5, 0, 5, 0, 0, 0, 5], 2) == 6   # [5, 0, 0, 0, 5]... or something longer?

if RUN_TESTS:
    tests()