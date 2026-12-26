class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        
        hash = {}
        res = []

        for i in range(len(nums2)):

            if nums2[i] not in hash:
                hash[nums2[i]] = i

        for num in nums1:

            i = hash[num]
            found = False

            while i < len(nums2):

                if nums2[i] > num:
                    res.append(nums2[i])
                    found = True
                    break
                i += 1
            
            if not found:
                res.append(-1)

        return res
