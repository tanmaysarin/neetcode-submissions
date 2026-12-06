class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []

        def dfs(i, cur, total):
            if total == target:
                res.append(cur.copy())
                return
            
            if i >= len(candidates) or total > target:
                return
            
            cur.append(candidates[i])
            # We add the chose position again and again
            dfs(i, cur, total + candidates[i])
            cur.pop()
            # We leave it and move on to next position along with the initial position
            dfs(i+1, cur, total)
        
        dfs(0, [], 0)
        return res