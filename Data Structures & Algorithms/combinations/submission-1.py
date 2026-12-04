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
            
            for j in range(currNum, n+1):
                subset.append(j)
                dfs(j+1)
                subset.pop()
        
        dfs(1)
        return output