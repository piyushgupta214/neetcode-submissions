#Recursive Solution
class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        def dfs(idx):
            if idx == len(nums):
                return [[]]
            resPerms = []
            perms = dfs(idx+1)
            for p in perms:
                for i in range(len(p)+1):
                    pCopy = p.copy()
                    pCopy.insert(i, nums[idx])
                    resPerms.append(pCopy)
            return resPerms
        
        return dfs(0)