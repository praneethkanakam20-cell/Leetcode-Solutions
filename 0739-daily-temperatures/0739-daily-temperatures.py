class Solution(object):
    def dailyTemperatures(self, t):
        n=len(t)
        a=[0]*n
        s=[]
        for i in range(len(t)):
            while s and t[i]>t[s[-1]]:
                p=s.pop()
                a[p]=i-p
            s.append(i)
        return a