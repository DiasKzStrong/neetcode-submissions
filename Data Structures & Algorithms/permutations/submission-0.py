class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        path = []
        used = set()

        def dfs(i):
            if len(path) == len(nums):
                res.append(path.copy())
                return

            if i == len(nums):
                return

            # TAKE
            if i not in used:
                path.append(nums[i])
                used.add(i)

                dfs(0)  # Start choosing the next position

                path.pop()
                used.remove(i)

            # SKIP
            dfs(i + 1)

        dfs(0)
        return res