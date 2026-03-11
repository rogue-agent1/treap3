#!/usr/bin/env python3
"""Treap (tree+heap) — randomized BST. Zero deps."""
import random
class Node:
    def __init__(self,key):self.key=key;self.pri=random.random();self.left=self.right=None;self.size=1
def _size(n):return n.size if n else 0
def _update(n):
    if n:n.size=1+_size(n.left)+_size(n.right)
def split(n,key):
    if not n:return None,None
    if key<n.key:l,n.left=split(n.left,key);_update(n);return l,n
    else:n.right,r=split(n.right,key);_update(n);return n,r
def merge(l,r):
    if not l or not r:return l or r
    if l.pri>r.pri:l.right=merge(l.right,r);_update(l);return l
    else:r.left=merge(l,r.left);_update(r);return r
class Treap:
    def __init__(self):self.root=None
    def insert(self,key):l,r=split(self.root,key);self.root=merge(merge(l,Node(key)),r)
    def delete(self,key):
        l,r=split(self.root,key-0.5);rl,rr=split(r,key+0.5)
        if rl:rl=merge(rl.left,rl.right)
        self.root=merge(l,merge(rl,rr))
    def search(self,key):
        n=self.root
        while n:
            if key==n.key:return True
            n=n.left if key<n.key else n.right
        return False
    def kth(self,k):
        n=self.root
        while n:
            ls=_size(n.left)
            if k==ls:return n.key
            elif k<ls:n=n.left
            else:k-=ls+1;n=n.right
def test():
    random.seed(42);t=Treap()
    for v in [5,3,7,1,4,6,8]:t.insert(v)
    assert t.search(4);assert not t.search(2)
    assert t.kth(0)==1;assert t.kth(3)==4
    t.delete(4);assert not t.search(4)
    print("All tests passed!")
if __name__=="__main__":test()
