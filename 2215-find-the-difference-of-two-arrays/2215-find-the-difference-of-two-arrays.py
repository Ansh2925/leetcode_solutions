class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        res = []
        num1 = []
        num2 = []

        for num in nums1:
            if num not in nums2:
                if num not in num1:
                    num1.append(num)

        for num in nums2:
            if num not in nums1:
                if num not in num2:
                    num2.append(num)


        res.append(num1)
        res.append(num2)

        return res
