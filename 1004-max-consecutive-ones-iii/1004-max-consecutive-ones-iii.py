class Solution(object):
    def longestOnes(self, a, k):
        f={0:0,
            1:0
            }
        lc=0
        ll=0
        l=0
        for i in range(len(a)):
            f[a[i]]=f.get(a[i],0)+1
            lc=max(lc,f[1])
            while (i-l+1)-lc>k:
                f[a[l]]-=1
                l+=1
            ll=max(ll,i-l+1)
        return ll