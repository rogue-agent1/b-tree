#!/usr/bin/env python3
"""B-tree — balanced tree for databases and file systems."""
import sys

class BTreeNode:
    def __init__(self, t, leaf=True):
        self.t, self.leaf = t, leaf; self.keys = []; self.children = []

class BTree:
    def __init__(self, t=3):
        self.t = t; self.root = BTreeNode(t)
    def search(self, k, n=None):
        n = n or self.root; i = 0
        while i < len(n.keys) and k > n.keys[i]: i += 1
        if i < len(n.keys) and n.keys[i] == k: return True
        if n.leaf: return False
        return self.search(k, n.children[i])
    def insert(self, k):
        r = self.root
        if len(r.keys) == 2*self.t - 1:
            s = BTreeNode(self.t, False); s.children.append(r)
            self._split(s, 0); self.root = s
        self._insert_nonfull(self.root, k)
    def _split(self, parent, i):
        t = self.t; y = parent.children[i]
        z = BTreeNode(t, y.leaf); z.keys = y.keys[t:]; y.keys = y.keys[:t-1]
        mid = y.keys[t-1] if len(y.keys) >= t else z.keys.pop(0)
        y.keys = y.keys[:t-1]
        if not y.leaf: z.children = y.children[t:]; y.children = y.children[:t]
        parent.children.insert(i+1, z); parent.keys.insert(i, mid)
    def _insert_nonfull(self, n, k):
        i = len(n.keys) - 1
        if n.leaf:
            n.keys.append(k); n.keys.sort()
        else:
            while i >= 0 and k < n.keys[i]: i -= 1
            i += 1
            if len(n.children[i].keys) == 2*self.t - 1:
                self._split(n, i)
                if k > n.keys[i]: i += 1
            self._insert_nonfull(n.children[i], k)
    def inorder(self):
        res = []; self._inorder(self.root, res); return res
    def _inorder(self, n, res):
        for i in range(len(n.keys)):
            if not n.leaf: self._inorder(n.children[i], res)
            res.append(n.keys[i])
        if not n.leaf and n.children: self._inorder(n.children[-1], res)

def main():
    bt = BTree(3)
    for x in [10,20,5,6,12,30,7,17]: bt.insert(x)
    print(f"Inorder: {bt.inorder()}")
    print(f"Search 6: {bt.search(6)}, Search 15: {bt.search(15)}")

if __name__ == "__main__": main()
