#!/usr/bin/env python3
"""BK-tree for fuzzy string matching."""
import sys
def lev(a,b):
    if not a: return len(b)
    if not b: return len(a)
    m=[[0]*(len(b)+1) for _ in range(len(a)+1)]
    for i in range(len(a)+1): m[i][0]=i
    for j in range(len(b)+1): m[0][j]=j
    for i in range(1,len(a)+1):
        for j in range(1,len(b)+1):
            m[i][j]=min(m[i-1][j]+1,m[i][j-1]+1,m[i-1][j-1]+(a[i-1]!=b[j-1]))
    return m[-1][-1]
class BKTree:
    def __init__(self,w): self.w=w; self.ch={}
    def add(self,w):
        d=lev(self.w,w); n=self
        while d in n.ch: n=n.ch[d]; d=lev(n.w,w)
        n.ch[d]=BKTree(w)
    def search(self,w,tol):
        res=[]; d=lev(self.w,w)
        if d<=tol: res.append((self.w,d))
        for i in range(max(1,d-tol),d+tol+1):
            if i in self.ch: res+=self.ch[i].search(w,tol)
        return res
words=open(sys.argv[1]).read().split() if len(sys.argv)>1 else ['cat','car','cart','bar','card','care','dare','far']
tree=BKTree(words[0])
for w in words[1:]: tree.add(w)
query=sys.argv[2] if len(sys.argv)>2 else 'car'
tol=int(sys.argv[3]) if len(sys.argv)>3 else 2
results=sorted(tree.search(query,tol),key=lambda x:x[1])
print(f"Fuzzy matches for '{query}' (tolerance={tol}):")
for w,d in results: print(f"  {w} (distance={d})")
