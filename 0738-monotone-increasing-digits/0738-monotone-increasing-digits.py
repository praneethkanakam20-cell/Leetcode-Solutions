class Solution(object):
    def monotoneIncreasingDigits(self, n):
        l=list(str(n))
        m=len(l)
        for i in range(len(l)-1,0,-1):
            if int(l[i])<int(l[i-1]):
                l[i-1]=str(int(l[i-1])-1)
                m=i
        for i in range(m,len(l)):
            l[i]="9"
        return int("".join(l))