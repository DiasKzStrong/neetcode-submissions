class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res = []
        comb = []

        def dfs(i, cur):
            if cur == target:
                res.append(comb.copy())
                return 
            
            if cur > target or i == len(candidates):
                return 
        
            comb.append(candidates[i])
            dfs(i+1, cur + candidates[i])
            comb.pop()

            j = i + 1

            while j < len(candidates) and candidates[j] == candidates[i]:
                j += 1

            dfs(j, cur)

        dfs(0, 0)
        return res