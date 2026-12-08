# Patch Rollout
# A data center is a grid of server slots, given as a list of strings:

# 'P': a server that's already patched
# 'U': an unpatched server
# '.': an empty slot
# Every minute, each patched server passes the patch to its unpatched neighbours up, down, left and right, not diagonally. The patch can't cross an empty slot.

# Write rollout_time(grid: list[str]) -> int to return the number of minutes until every server is patched, or -1 if some server can never be reached.

from collections import deque

def rollout_time(grid: list[str]) -> int:
    q = deque([])
    grid = [list(row) for row in grid]
    minutes = 0
    width = len(grid[0]) if grid else 0
    height = len(grid)
    how_many_unpatched = 0

    # queue all patched servers
    for i, row in enumerate(grid):
        for j, server in enumerate(grid[i]):
            if server == 'P':
                q.append((j, i))
            if server == 'U':
                how_many_unpatched += 1

    if not how_many_unpatched:
        return 0

    while q:
        # track if we patched something, so only then minutes would be incremented
        something_patched_in_iteration = False

        # take a queue length so to process each minute separately
        queue_len = len(q)

        # while in the same minute, process servers from the queue
        while queue_len > 0:
            queue_len -= 1
            x, y = q.popleft()

            # check the neighbours
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                new_x = x + dx
                new_y = y + dy

                if 0 <= new_x < width and 0 <= new_y < height:
                    if grid[new_y][new_x] == 'U':
                        something_patched_in_iteration = True
                        how_many_unpatched -= 1
                        grid[new_y][new_x] = 'P'
                        q.append((new_x, new_y))

        if something_patched_in_iteration:
            minutes += 1

    return minutes if not how_many_unpatched else -1


RUN_TESTS = True

def tests():
    assert rollout_time([]) == 0
    assert rollout_time(["..."]) == 0                         # no servers at all
    assert rollout_time(["P"]) == 0                           # already done
    assert rollout_time(["U"]) == -1                          # nothing to spread from
    assert rollout_time(["PU"]) == 1

    assert rollout_time(["PUU"]) == 2
    assert rollout_time(["UUU",
                         "UPU",
                         "UUU"]) == 2                         # corners take 2: no diagonal moves
    assert rollout_time(["PUU",
                         "U..",
                         "UUU"]) == 4                         # has to go around the empty slots
    assert rollout_time(["PUU",
                         "UU.",
                         "U.U"]) == -1                        # bottom-right server is cut off
    assert rollout_time(["P..U"]) == -1
    assert rollout_time(["PUUU",
                         "UUUU",
                         "UUUP"]) == 2                        # two starting points spread at the same time
    assert rollout_time(["P.U",
                         "UUU",
                         "U.P"]) == 2

if RUN_TESTS:
    tests()