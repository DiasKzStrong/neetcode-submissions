class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        res = []
        subset = []
        used = set()

        def dfs(i):
            if subset in res:
                return

            if i >= len(nums):
                res.append(subset[:])
                return 

            subset.append(nums[i])
            dfs(i+1)
            subset.pop()

            

            dfs(i+1)
    
        dfs(0)

        return res