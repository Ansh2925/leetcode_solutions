class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        minimum = float('inf')
        left = 0

        summation = 0

        for right in range(len(nums)):

            summation += nums[right]

            while summation >= target:
                minimum = min(minimum, right - left + 1)
                summation -= nums[left]
                left += 1
            

        if minimum == float('inf'):
            return 0
        else:
            return minimum