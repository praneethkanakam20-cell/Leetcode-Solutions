class Solution(object):
    def numberOfSubarrays(self, nums, k):
        a=list(nums)
        for i in range(len(nums)):
            if nums[i]%2==0:
                a[i]=0
            else:
                a[i]=1
        def sumx(a,x):
            if x<0:
                return 0
            s,c,l=0,0,0
            for i in range(len(a)):
                s+=a[i]
                while l<=i and s>x:
                    s-=a[l]
                    l+=1
                if s<=x:
                    c+=i-l+1
            return c
        return sumx(a,k)-sumx(a,k-1)