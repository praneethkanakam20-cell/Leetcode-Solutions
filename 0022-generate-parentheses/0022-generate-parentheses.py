class Solution(object):
    def generateParenthesis(self, n):
        r=[]
        def backtrack(s,oc,cc):
            if len(s)==n*2:
                r.append(s)
                return
            if oc<n:
                backtrack(s+"(",oc+1,cc)
            if cc<oc:
                backtrack(s+")",oc,cc+1)
        backtrack("",0,0)
        return r