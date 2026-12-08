# topological sort (dependency ordering): each pair (a, b) means "b comes before a", d maps each item to the items that depend on it, and cnt keeps track of how many prerequisites each item has.

from collections import defaultdict, deque

lst = [(2, 0), (1, 0), (3, 1)]

def ordering(n: int, l: list[tuple[int, int]]):
    res = []
    cnt = [0] * n
    d = [[] for _ in range(n)]

    for a, b in l:
        d[b].append(a)
        cnt[a] += 1

    print(d, cnt)

    q = deque(i for i in range(n) if cnt[i] == 0)

    while q:
        print('going in the loop')
        el = q.popleft()
        res.append(el)

        for dep in d[el]:
            cnt[dep] -= 1

            if cnt[dep] == 0:
                q.append(dep)

    return res if len(res) == n else []





def tests():
    assert ordering(1, []) == [0]
    assert ordering(2, [(1,0)]) == [0,1]
    assert ordering(3, [(1, 0), (2, 0)]) == [0, 1, 2]
    assert ordering(2, [(1,0), (0,1)]) == []

tests()
