class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        
        char_map = {
            "2" : "abc",
            "3" : "def",
            "4" : "ghi",
            "5" : "jkl",
            "6" : "mno",
            "7" : "pqrs",
            "8" : "tuv",
            "9" : "wxyz"
        }
        
        res = []

        def backtrack(idx, subset):

            if idx >= len(digits):
                res.append("".join(subset))
                return

            for ch in char_map[digits[idx]]:
                subset.append(ch)
                backtrack(idx+1, subset)
                subset.pop()

        backtrack(0, [])
        return res


