class Solution(object):
    def productExceptSelf(self, nums):
        a=[1]*len(nums)
        p=1
        for i in range(len(nums)):
            a[i]*=p
            p*=nums[i]
        s=1
        for i in range(len(nums)-1,-1,-1):
            a[i]*=s
            s*=nums[i]
        return a