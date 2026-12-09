# 64-Maze Blitz: Fastest Python Solver Wins
# Shortest-path (BFS) solver for batches of grid mazes.
# Reads /input/<id>.in, writes /output/<id>.out (dirs overridable via
# MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR). Stdlib only, no network.
# Method: bidirectional layer-by-layer BFS from 'S' and 'E' over a flat
# grid padded with walls, so no bounds checks are needed. Each side
# expands its smaller frontier; the search stops as soon as either side
# is exhausted (unreachable) or the frontiers meet. Visited cells are
# marked in the grid itself (1 = reached from S, 2 = reached from E),
# exact depths live in a plain int list used only when the frontiers
# meet, and the queue is a plain list with a head index -- no per-cell
# dict/set/tuple work, no coordinate pairs.

import os

WALL = 35  # ord('#')
OPEN = 46  # ord('.')


def solve_maze(rows, r, c):
    w = c + 2
    pad = b"#" * w
    grid = bytearray(pad)
    for row in rows:
        grid += b"#" + row + b"#"
    grid += pad
    s = grid.find(b"S")
    e = grid.find(b"E")
    dist = [0] * len(grid)
    dist[s] = 1
    dist[e] = -1
    grid[s] = 1
    grid[e] = 2
    qs = [s]
    qe = [e]
    hs = he = 0
    ds = de = 0
    g = grid
    ap_s = qs.append
    ap_e = qe.append
    while hs < len(qs) and he < len(qe):
        if len(qs) - hs <= len(qe) - he:
            end = len(qs)
            nd = ds + 1
            nd1 = nd + 1
            while hs < end:
                cell = qs[hs]
                hs += 1
                n = cell - w
                ch = g[n]
                if ch == OPEN:
                    g[n] = 1
                    dist[n] = nd1
                    ap_s(n)
                elif ch == 2:
                    return nd + (-dist[n] - 1)
                n = cell + w
                ch = g[n]
                if ch == OPEN:
                    g[n] = 1
                    dist[n] = nd1
                    ap_s(n)
                elif ch == 2:
                    return nd + (-dist[n] - 1)
                n = cell - 1
                ch = g[n]
                if ch == OPEN:
                    g[n] = 1
                    dist[n] = nd1
                    ap_s(n)
                elif ch == 2:
                    return nd + (-dist[n] - 1)
                n = cell + 1
                ch = g[n]
                if ch == OPEN:
                    g[n] = 1
                    dist[n] = nd1
                    ap_s(n)
                elif ch == 2:
                    return nd + (-dist[n] - 1)
            ds = nd
        else:
            end = len(qe)
            nd = de + 1
            nd1 = -(nd + 1)
            while he < end:
                cell = qe[he]
                he += 1
                n = cell - w
                ch = g[n]
                if ch == OPEN:
                    g[n] = 2
                    dist[n] = nd1
                    ap_e(n)
                elif ch == 1:
                    return nd + (dist[n] - 1)
                n = cell + w
                ch = g[n]
                if ch == OPEN:
                    g[n] = 2
                    dist[n] = nd1
                    ap_e(n)
                elif ch == 1:
                    return nd + (dist[n] - 1)
                n = cell - 1
                ch = g[n]
                if ch == OPEN:
                    g[n] = 2
                    dist[n] = nd1
                    ap_e(n)
                elif ch == 1:
                    return nd + (dist[n] - 1)
                n = cell + 1
                ch = g[n]
                if ch == OPEN:
                    g[n] = 2
                    dist[n] = nd1
                    ap_e(n)
                elif ch == 1:
                    return nd + (dist[n] - 1)
            de = nd
    return -1


def solve(data):
    lines = data.split(b"\n")
    t = int(lines[0])
    idx = 1
    out = []
    for _ in range(t):
        r, c = map(int, lines[idx].split())
        idx += 1
        rows = lines[idx:idx + r]
        idx += r
        out.append(str(solve_maze(rows, r, c)))
    return ("\n".join(out) + "\n").encode()


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    for name in sorted(os.listdir(in_dir)):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(in_dir, name), "rb") as f:
            data = f.read()
        result = solve(data)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as f:
            f.write(result)


if __name__ == "__main__":
    main()
