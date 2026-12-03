class Solution(object):
    def findMaxLength(self, a):
        f={0:-1}
        s,l=0,0
        for i in range(len(a)):
            if a[i]==0:
                s-=1
            else :
                s+=1
            if s in f:
                l=max(l,i-f[s])
            else:
                f[s]=i
        return l