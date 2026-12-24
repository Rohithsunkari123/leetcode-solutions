class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        nums1 = []
        nums2 = []

        for i in nums:
            if i >= 0:
                nums1.append(i)
            else:
                nums2.append(i)

        l = 0
        temp = []

        while l < len(nums1):
            temp.append(nums1[l])
            temp.append(nums2[l])
            l += 1

        return temp