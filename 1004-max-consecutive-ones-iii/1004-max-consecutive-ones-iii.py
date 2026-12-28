class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        maximum = 0
        left = 0
        right = 0
        zeros = 0

        while right < len(nums):

            if nums[right] == 0:
                zeros += 1

            while zeros > k:
                if nums[left] == 0:
                    zeros -= 1

                left += 1

            if zeros <= k:
                maximum = max(maximum, right - left +1)
            right += 1

        return maximum
        