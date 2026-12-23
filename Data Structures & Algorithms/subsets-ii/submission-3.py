class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        res = []
        subset = []

        def dfs(i):
            if i >= len(nums):
                res.append(subset[:])
                return 

            subset.append(nums[i])
            dfs(i+1)
            subset.pop()

            j = i + 1
            while j < len(nums) and nums[j] == nums[i]:
                j += 1

            dfs(j)
    
        dfs(0)

        return res