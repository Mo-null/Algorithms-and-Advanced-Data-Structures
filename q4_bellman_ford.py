from math import inf

s = input("Source: ")
edges = [(u, v, int(w)) for u, v, w in (e.split(",") for e in input("Edges u,v,w: ").split())]
V = {x for e in edges for x in e[:2]} | {s}
M = {v: inf for v in V}
M[s] = 0
pred = {v: None for v in V}

for i in range(1, len(V) + 1):
    changed = False
    for u, v, w in edges:
        if M[u] + w < M[v]:
            M[v], pred[v], changed = M[u] + w, u, True
    print("Round", i, M)
    if not changed:
        break
else:
    print("Negative cycle reachable from the source")
    exit()

for v in sorted(V):
    path, x = [], v
    while x is not None:
        path.append(x)
        x = pred[x]
    print(v, M[v], " -> ".join(path[::-1]) if M[v] < inf else "(unreachable)")
