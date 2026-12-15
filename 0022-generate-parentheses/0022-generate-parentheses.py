class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        res = []
        brackets = [""]*(n*2)
        self.backtrack(0, 0, brackets, res)
        return res
        
    def backtrack(self, idx, total, brackets, res):

        if idx >= len(brackets):
            if total == 0:
                res.append("".join(brackets))
            return

        if total > len(brackets) // 2:
            return
        elif total < 0:
            return

        brackets[idx] = "("
        Sum = total + 1
        self.backtrack(idx+1, Sum, brackets, res)
        brackets[idx] = ")"
        Sum = total -1
        self.backtrack(idx+1, Sum, brackets, res)