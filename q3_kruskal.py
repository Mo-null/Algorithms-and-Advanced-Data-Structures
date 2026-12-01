def find(v):
    if parent[v] != v:
        parent[v] = find(parent[v])
    return parent[v]

def union(a, b):
    if size[a] < size[b]:
        a, b = b, a
    parent[b] = a
    size[a] += size[b]

edges = [(u, v, int(w)) for u, v, w in (e.split(",") for e in input("Edges u,v,w: ").split())]
parent = {x: x for e in edges for x in e[:2]}
size = {x: 1 for x in parent}

T, cost = [], 0
for u, v, w in sorted(edges, key=lambda e: e[2]):
    if find(u) != find(v):
        union(find(u), find(v))
        T.append((u, v, w))
        cost += w
print("MST edges:", T)
print("Total cost:", cost)
