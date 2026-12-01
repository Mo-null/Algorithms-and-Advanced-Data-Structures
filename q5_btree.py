from bisect import bisect_left as pos

class Node:
    def __init__(self, keys=None, kids=None):
        self.keys = keys or []
        self.kids = kids or []

class BTree:
    def __init__(self, m):
        self.m = m
        self.min = (m + 1) // 2 - 1
        self.root = Node()

    def search(self, k):
        node = self.root
        while node:
            i = pos(node.keys, k)
            if i < len(node.keys) and node.keys[i] == k:
                return node
            node = node.kids[i] if node.kids else None

    def insert(self, k):
        node, path = self.root, []
        while node.kids:
            i = pos(node.keys, k)
            path.append((node, i))
            node = node.kids[i]
        node.keys.insert(pos(node.keys, k), k)
        while len(node.keys) == self.m:
            mid = self.m // 2
            right = Node(node.keys[mid + 1:], node.kids[mid + 1:])
            k = node.keys[mid]
            node.keys, node.kids = node.keys[:mid], node.kids[:mid + 1]
            if not path:
                self.root = Node([k], [node, right])
                return
            node, i = path.pop()
            node.keys.insert(i, k)
            node.kids.insert(i + 1, right)

    def delete(self, k):
        node, path = self.root, []
        while True:
            i = pos(node.keys, k)
            if i < len(node.keys) and node.keys[i] == k:
                break
            if not node.kids:
                return
            path.append((node, i))
            node = node.kids[i]
        if node.kids:
            path.append((node, i))
            leaf = node.kids[i]
            while leaf.kids:
                path.append((leaf, len(leaf.kids) - 1))
                leaf = leaf.kids[-1]
            node.keys[i] = leaf.keys.pop()
            node = leaf
        else:
            node.keys.remove(k)
        while node is not self.root and len(node.keys) < self.min:
            parent, i = path.pop()
            left = parent.kids[i - 1] if i > 0 else None
            right = parent.kids[i + 1] if i + 1 < len(parent.kids) else None
            if left and len(left.keys) > self.min:
                node.keys.insert(0, parent.keys[i - 1])
                parent.keys[i - 1] = left.keys.pop()
                if left.kids:
                    node.kids.insert(0, left.kids.pop())
                return
            if right and len(right.keys) > self.min:
                node.keys.append(parent.keys[i])
                parent.keys[i] = right.keys.pop(0)
                if right.kids:
                    node.kids.append(right.kids.pop(0))
                return
            j = i if right else i - 1
            a, b = (node, right) if right else (left, node)
            a.keys += [parent.keys.pop(j)] + b.keys
            a.kids += b.kids
            parent.kids.pop(j + 1)
            node = parent
        if not self.root.keys and self.root.kids:
            self.root = self.root.kids[0]

    def show(self):
        level = [self.root]
        while level:
            print([n.keys for n in level])
            level = [c for n in level for c in n.kids]

m, *keys = map(int, input("Order and keys to insert: ").split())
t = BTree(m)
for k in keys:
    t.insert(k)
t.show()
k = int(input("Search key: "))
print("Found" if t.search(k) else "Not found")
k = int(input("Delete key: "))
t.delete(k)
t.show()
