#!/usr/bin/env python3
"""b_tree - B-tree implementation."""
import sys,json
class BNode:
    def __init__(s,leaf=True):s.keys=[];s.children=[];s.leaf=leaf
class BTree:
    def __init__(s,t=3):s.root=BNode();s.t=t
    def search(s,k,x=None):
        x=x or s.root;i=0
        while i<len(x.keys) and k>x.keys[i]:i+=1
        if i<len(x.keys) and k==x.keys[i]:return True
        if x.leaf:return False
        return s.search(k,x.children[i])
    def insert(s,k):
        r=s.root
        if len(r.keys)==2*s.t-1:
            n=BNode(False);n.children=[r];s._split(n,0);s.root=n
        s._insert_non_full(s.root,k)
    def _insert_non_full(s,x,k):
        i=len(x.keys)-1
        if x.leaf:
            x.keys.append(0);
            while i>=0 and k<x.keys[i]:x.keys[i+1]=x.keys[i];i-=1
            x.keys[i+1]=k
        else:
            while i>=0 and k<x.keys[i]:i-=1
            i+=1
            if len(x.children[i].keys)==2*s.t-1:s._split(x,i);
            if k>x.keys[i]:i+=1
            s._insert_non_full(x.children[i],k)
    def _split(s,x,i):
        t=s.t;y=x.children[i];z=BNode(y.leaf)
        x.keys.insert(i,y.keys[t-1]);x.children.insert(i+1,z)
        z.keys=y.keys[t:];y.keys=y.keys[:t-1]
        if not y.leaf:z.children=y.children[t:];y.children=y.children[:t]
    def inorder(s,x=None):
        x=x or s.root;result=[]
        for i,k in enumerate(x.keys):
            if not x.leaf:result.extend(s.inorder(x.children[i]))
            result.append(k)
        if not x.leaf:result.extend(s.inorder(x.children[-1]))
        return result
if __name__=="__main__":
    t=BTree(3);data=[10,20,5,6,12,30,7,17,3,1,15,25,35,40]
    for d in data:t.insert(d)
    print(f"Inserted: {data}");print(f"Inorder: {t.inorder()}")
    for k in[6,13,30]:print(f"Search {k}: {'found' if t.search(k) else 'not found'}")
