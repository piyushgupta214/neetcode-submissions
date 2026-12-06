class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
    
        if not digits:
            return []
            
        digitMap = {
            "2": ["a", "b", "c"],
            "3": ["d", "e", "f"],
            "4": ["g", "h", "i"],
            "5": ["j", "k", "l"],
            "6": ["m", "n", "o"],
            "7": ["p", "q", "r", "s"],
            "8": ["t", "u", "v"],
            "9": ["w", "x", "y", "z"]
        }

        output = []
        subset = []

        def dfs(idx):
            if idx == len(digits):
                output.append("".join(subset))
                return
            
            for char in digitMap[digits[idx]]:
                subset.append(char)
                dfs(idx+1)
                subset.pop()
            
        dfs(0)
        return output
       
        
        