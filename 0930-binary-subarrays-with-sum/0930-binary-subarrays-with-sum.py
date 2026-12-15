class Solution(object):
    def numSubarraysWithSum(self, nums, goal):
        def subx(nums,k):
            if k<0:
                return 0
            s,c,l=0,0,0
            for i in range(len(nums)):
                s+=nums[i]
                while l<i and s>k:
                    s-=nums[l]
                    l+=1
                if s<=k:
                    c+=i-l+1
            return c
        return subx(nums,goal) - subx(nums,goal-1)