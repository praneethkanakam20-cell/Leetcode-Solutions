class Solution(object):
    def longestWPI(self, h):
        f={}
        a=0
        s=0
        for i in range(len(h)):
            if h[i]>8:
                s+=1
            else:
                s-=1
            if s>0:
                a=i+1
            elif s-1 in f:
                a=max(a,i-f[s-1])
            if s not in f:
                f[s]=i
        return a