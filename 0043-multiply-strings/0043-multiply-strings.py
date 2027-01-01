class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == "0" or num2 == "0":
            return "0"

        res = [0]*(len(num1) + len(num2))

        for i in range(len(num1) -1, -1, -1):
            for j in range(len(num2) -1, -1, -1):

                dig1 = ord(num1[i]) - ord('0')
                dig2 = ord(num2[j]) - ord('0')

                total = dig1 * dig2 + res[i + j +1]

                res[i + j + 1] = total % 10
                res[i + j] += total // 10


        return ''.join(map(str, res)).lstrip('0')



