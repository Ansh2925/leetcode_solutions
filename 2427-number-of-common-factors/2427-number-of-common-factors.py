class Solution:
    def commonFactors(self, a: int, b: int) -> int:
        
        count = 0

        n = min(a,b)

        for x in range(1, n+1):
            if a % x == 0 and b % x == 0:
                count += 1

        return count