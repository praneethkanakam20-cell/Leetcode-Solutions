class Solution(object):
    def minOperations(self, nums):
        parent = {}

        def find(x):
            if x not in parent:
                parent[x] = x

            if parent[x] != x:
                parent[x] = find(parent[x])

            return parent[x]

        l = 0
        r = len(nums) - 1
        c = 0

        while l < r:
            a = find(nums[l])
            b = find(nums[r])

            if a != b:
                parent[b] = a
                c += 1

            l += 1
            r -= 1

        return c