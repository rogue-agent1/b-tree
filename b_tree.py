import argparse

class BTreeNode:
    def __init__(self, leaf=True):
        self.keys = []; self.children = []; self.leaf = leaf

class BTree:
    def __init__(self, t=3):
        self.root = BTreeNode(); self.t = t
    def search(self, node, key):
        i = 0
        while i < len(node.keys) and key > node.keys[i]: i += 1
        if i < len(node.keys) and key == node.keys[i]: return True
        if node.leaf: return False
        return self.search(node.children[i], key)
    def insert(self, key):
        root = self.root
        if len(root.keys) == 2*self.t - 1:
            new_root = BTreeNode(False); new_root.children.append(self.root)
            self._split(new_root, 0); self.root = new_root
        self._insert_nonfull(self.root, key)
    def _split(self, parent, i):
        t = self.t; y = parent.children[i]; z = BTreeNode(y.leaf)
        parent.keys.insert(i, y.keys[t-1])
        parent.children.insert(i+1, z)
        z.keys = y.keys[t:]; y.keys = y.keys[:t-1]
        if not y.leaf: z.children = y.children[t:]; y.children = y.children[:t]
    def _insert_nonfull(self, node, key):
        i = len(node.keys) - 1
        if node.leaf:
            node.keys.append(0)
            while i >= 0 and key < node.keys[i]: node.keys[i+1] = node.keys[i]; i -= 1
            node.keys[i+1] = key
        else:
            while i >= 0 and key < node.keys[i]: i -= 1
            i += 1
            if len(node.children[i].keys) == 2*self.t - 1:
                self._split(node, i)
                if key > node.keys[i]: i += 1
            self._insert_nonfull(node.children[i], key)
    def traverse(self):
        result = []
        def _trav(node):
            for i, key in enumerate(node.keys):
                if not node.leaf: _trav(node.children[i])
                result.append(key)
            if not node.leaf: _trav(node.children[-1])
        _trav(self.root); return result

def main():
    p = argparse.ArgumentParser(description="B-tree")
    p.add_argument("--demo", action="store_true")
    p.add_argument("-t", "--order", type=int, default=3)
    args = p.parse_args()
    if args.demo:
        bt = BTree(args.order)
        for v in [10, 20, 5, 6, 12, 30, 7, 17]:
            bt.insert(v)
        print(f"Traverse: {bt.traverse()}")
        print(f"Search 6: {bt.search(bt.root, 6)}")
        print(f"Search 15: {bt.search(bt.root, 15)}")
    else: p.print_help()

if __name__ == "__main__":
    main()
