class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:

        nums.sort()

        subsets = []
        outputs = []

        def dfs(currIdx):

            if currIdx >= len(nums):
                outputs.append(subsets.copy())
                return
            
            # choose the number at index
            subsets.append(nums[currIdx])
            dfs(currIdx +1) 
            # skip the number at index
            subsets.pop()
            while currIdx+1 < len(nums) and nums[currIdx] == nums[currIdx+1]:
                currIdx += 1
            dfs(currIdx+1)
        
        dfs(0)

        return outputs

        