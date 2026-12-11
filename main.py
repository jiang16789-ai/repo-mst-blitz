"""Exact minimum spanning tree total, pure Python 3.13, standard library only.

Reads one graph from /input/<id>.in and writes the exact MST total weight to
/output/<id>.out, or -1 when the graph has no spanning tree (disconnected).

Kruskal with edges packed into single integers: weight in the high bits and
both endpoints in 16 bits each (n <= 50,000 < 2^16), so one C-level sort of
plain ints orders every edge by weight without tuple comparisons. Union-find
uses path halving plus union by size.
"""
import os


def solve(data):
    it = map(int, data.split())
    n = next(it)
    m = next(it)
    if m == 0:
        return 0 if n < 2 else -1
    if m < n - 1:
        return -1  # fewer edges than a spanning tree needs
    # zip pulls three ints per edge off the same iterator: no intermediate
    # list of all ints and no index arithmetic.
    ks = [(w << 32) | (u << 16) | v for u, v, w in zip(it, it, it)]
    ks.sort()
    p = list(range(n))
    sz = [1] * n
    tot = 0
    c = 0
    need = n - 1
    for k in ks:
        u = (k >> 16) & 65535
        v = k & 65535
        if u == v:
            continue
        while p[u] != u:
            p[u] = p[p[u]]
            u = p[u]
        while p[v] != v:
            p[v] = p[p[v]]
            v = p[v]
        if u != v:
            if sz[u] < sz[v]:
                p[u] = v
                sz[v] += sz[u]
            else:
                p[v] = u
                sz[u] += sz[v]
            tot += k >> 32
            c += 1
            if c == need:
                return tot
    return tot if c == need else -1


def main():
    ind = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    outd = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = next(f for f in os.listdir(ind) if f.endswith(".in"))
    data = open(os.path.join(ind, name), "rb").read()
    ans = solve(data)
    os.makedirs(outd, exist_ok=True)
    with open(os.path.join(outd, name[:-3] + ".out"), "w") as f:
        f.write(str(ans) + "\n")


if __name__ == "__main__":
    main()
