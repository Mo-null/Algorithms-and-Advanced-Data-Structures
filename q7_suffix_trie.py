def build(T):
    root = {}
    for i in range(len(T) - 1, -1, -1):
        node, j = root, i
        while T[j] in node:
            node = node[T[j]]
            j += 1
        for k in range(j, len(T)):
            node[T[k]] = {}
            node = node[T[k]]
    return root

def search(root, P):
    for c in P:
        if c not in root:
            return False
        root = root[c]
    return True

def show(node, depth=0):
    for c in node:
        print("  " * depth + c)
        show(node[c], depth + 1)

T = input("Text: ")
root = build(T)
show(root)
print("Pattern is a substring:", search(root, input("Pattern: ")))
