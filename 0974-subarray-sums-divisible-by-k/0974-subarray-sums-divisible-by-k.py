class Solution(object):
    def subarraysDivByK(self, a, k):
        f={0:1}
        s=0
        c=0
        for i in range(len(a)):
            s+=a[i]
            r=s%k
            if r in f:
                c+=f[r]
            f[r]=f.get(r,0)+1
        return c
                
        