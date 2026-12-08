# Upload Bandwidth
# A backup job uploads files in the given order and must finish within hours hours. Each hour the uploader sends files from the front of the queue until the next file would push that hour's total over a limit cap. A file can't be split across hours, and the order can't change.

# Write min_cap(files: list[int], hours: int) -> int to return the smallest cap that finishes all the files within hours hours.

def hours_needed(files, cap):
    # go through the files in order, keeping a running total for the current hour
    # if adding the next file would go over cap -> start a new hour
    hours_count = 1
    files_sum = 0

    for file in files:
        if files_sum + file > cap:
            hours_count += 1
            files_sum = 0
        files_sum += file

    return hours_count

def test_hours_needed():
    assert hours_needed([7, 2, 5, 10, 8], 10) == 4
    assert hours_needed([7, 2, 5, 10, 8], 18) == 2
    assert hours_needed([7, 2, 5, 10, 8], 32) == 1

test_hours_needed()


def min_cap(files: list[int], hours: int) -> int:
    smallest_cap = max(files)
    biggest_cap = sum(files)

    print(f'{smallest_cap=} {biggest_cap=}')

    lo, hi = smallest_cap, biggest_cap
    while lo < hi:
        mid = (lo + hi) // 2
        if hours_needed(files, mid) <= hours:
            hi = mid
        else:
            lo = mid + 1

    return hi

TESTS = 1


def tests():
    assert min_cap([5], 1) == 5
    assert min_cap([1, 2, 3, 4, 5], 1) == 15      # everything in one hour
    assert min_cap([1, 2, 3, 4, 5], 5) == 5       # one file per hour, so the biggest file decides
    assert min_cap([1, 2, 3, 4, 5], 2) == 9       # [1,2,3] [4,5]  or  [1,2,3,4] [5]... which is smaller?
    assert min_cap([7, 2, 5, 10, 8], 2) == 18     # [7,2,5] [10,8]
    assert min_cap([3, 2, 2, 4, 1, 4], 3) == 6    # [3,2] [2,4] [1,4]
    assert min_cap([1, 1, 1, 1], 10) == 1         # more hours than files

if TESTS:
    tests()