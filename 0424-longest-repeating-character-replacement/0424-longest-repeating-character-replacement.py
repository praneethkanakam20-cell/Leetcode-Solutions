class Solution(object):
    def characterReplacement(self, s, k):
        l=0
        f={}
        mf=0
        ml=0
        for r in range(len(s)):
            f[s[r]]=f.get(s[r],0)+1
            mf=max(mf,f[s[r]])
            while (r-l+1)-mf>k:
                f[s[l]]-=1
                l+=1
            ml=max(ml,r-l+1)
        return ml