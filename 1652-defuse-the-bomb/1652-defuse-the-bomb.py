class Solution:
    def decrypt(self, code: list[int], k: int) -> list[int]:
        if k == 0:
            return [0]*len(code)

        n = len(code)
        res = [0]*n
        for i in range(n):

            for j in range(1, abs(k)+1):
                if k > 0:
                    res[i] += code[(i+j)%n]
                else:
                    res[i] += code[(i-j)%n]

        return res