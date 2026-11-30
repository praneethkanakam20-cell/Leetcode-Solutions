class Solution(object):
    def subarraySum(self, nums, k):
        d={0:1}
        s=0
        c=0
        for i in range(len(nums)):
            s+=nums[i]
            if s-k in d:
                c+=d[s-k]
            d[s]=d.get(s,0)+1
        return c