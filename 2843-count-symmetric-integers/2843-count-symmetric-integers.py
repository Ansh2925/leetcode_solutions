class Solution:
    def countSymmetricIntegers(self, low: int, high: int) -> int:
        count = 0
        for i in range(low, high+1):
            s = str(i)

            if len(s) % 2 != 0:
                continue
                
            mid = len(s)//2

            left = s[:mid]
            right = s[mid:]

            left_sum = sum(map(int, left))
            right_sum = sum(map(int, right))

            if left_sum == right_sum:
                count += 1

        return count