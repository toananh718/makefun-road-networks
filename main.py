"""Multi-source Dijkstra over flat adjacency arrays (stdlib only)."""

import os
import sys
from heapq import heappush, heappop


def solve(raw):
    data = iter(map(int, raw.split()))
    try:
        t = next(data)
    except StopIteration:
        return ""
    answers = []

    for _ in range(t):
        n = next(data)
        m = next(data)
        s = next(data)

        sources = [next(data) for _ in range(s)]

        head = [-1] * n
        to = [0] * m
        weight = [0] * m
        link = [0] * m

        for i in range(m):
            u = next(data)
            v = next(data)
            w = next(data)
            to[i] = v
            weight[i] = w
            link[i] = head[u]
            head[u] = i

        inf = 10**30
        dist = [inf] * n
        heap = []

        for source in sources:
            if dist[source]:
                dist[source] = 0
                heappush(heap, (0, source))

        count = 0
        total = 0

        while heap:
            d, u = heappop(heap)
            if d != dist[u]:
                continue

            count += 1
            total += d

            i = head[u]
            while i != -1:
                v = to[i]
                nd = d + weight[i]
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd, v))
                i = link[i]

        answers.append(f"{count} {total}")

    return "\n".join(answers) + ("\n" if answers else "")


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    names = []
    if os.path.isdir(input_dir):
        names = sorted(name for name in os.listdir(input_dir) if name.endswith(".in"))

    if not names:
        sys.stdout.write(solve(sys.stdin.buffer.read()))
        return

    os.makedirs(output_dir, exist_ok=True)
    for name in names:
        with open(os.path.join(input_dir, name), "rb") as f:
            result = solve(f.read())
        out_name = name[:-3] + ".out"
        with open(os.path.join(output_dir, out_name), "w") as f:
            f.write(result)


if __name__ == "__main__":
    main()
