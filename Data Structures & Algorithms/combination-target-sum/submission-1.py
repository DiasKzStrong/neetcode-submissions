class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        comb = []

        def dfs(i, curr):
            if curr == target:
                res.append(comb.copy())
                return

            if curr > target or i == len(nums):
                return

            comb.append(nums[i])
            dfs(i, curr + nums[i])
            comb.pop()

            dfs(i+1, curr)

        dfs(0, 0)    

        return res