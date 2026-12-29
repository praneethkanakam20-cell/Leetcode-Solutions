class Solution(object):
    def nextGreaterElements(self, n):
        l=n*2
        a=[-1]*len(l)
        s=[]
        for i in range(len(l)):
            while s and l[i]>l[s[-1]]:
                p=s.pop()
                a[p]=l[i]
            s.append(i)
        return a[:len(n)]