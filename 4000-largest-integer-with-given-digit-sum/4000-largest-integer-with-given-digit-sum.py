class Solution:
    def largestInteger(self, n: int, s: int) -> int:
        
        res = -1

        for i in range(0, 10**n):

            digit_sum = sum(map(int, str(abs(i))))

            if digit_sum == s:
                res = max(res, i)


        return res