#Iterative Approach
class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:

        resPerms = [[]]

        for num in nums:
            newPerms = []
            for perm in resPerms:
                for i in range(len(perm)+1):
                    permCopy = perm.copy()
                    permCopy.insert(i, num)
                    newPerms.append(permCopy)

                    if i < len(perm) and perm[i] == num:
                        break
                resPerms = newPerms
        
        return resPerms
        