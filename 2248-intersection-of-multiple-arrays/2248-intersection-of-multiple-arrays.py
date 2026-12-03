class Solution:
    def intersection(self, nums: list[list[int]]) -> list[int]:
        res = nums[0]
        for i in range(1, len(nums)):

            res = list(set(res) & set(nums[i]))

        res.sort()

        return res
