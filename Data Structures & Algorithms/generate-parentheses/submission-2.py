class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        parents = []
        
        def dfs(open_, close_):
            if open_ == n and close_ == n:
                res.append("".join(parents))
                return 

            if open_ < n:
                parents.append("(")
                dfs(open_ + 1, close_)
                parents.pop()
                # dfs(open_ + 1, close_)
            if close_ < open_:
                parents.append(")")
                dfs(open_, close_ + 1)
                parents.pop()
                # dfs(open_, close_ + 1)

        dfs(0, 0)


        return res