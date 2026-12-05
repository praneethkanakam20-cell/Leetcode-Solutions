class Solution(object):
    def isAnagram(self, s, t):
        d1={}
        if len(s)!=len(t):
            return False
        for x in s:
            d1[x]=d1.get(x,0)+1
        for x in t:
            if x not in d1:
                return False
            d1[x]-=1
            if d1[x]<0:
                return False
        return True