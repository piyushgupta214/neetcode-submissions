class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        
        output = []
        subset = []

        def dfs(currNum):
            if len(subset) == k:
                output.append(subset.copy())
                return
            if currNum > n:
                return
            
            subset.append(currNum)
            dfs(currNum+1)
            subset.pop()
            dfs(currNum+1)
        
        dfs(1)

        return output
