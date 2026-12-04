class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        nums = []
        i = 0
        j = 0

        while i < len(nums1) and j < len(nums2):
            if nums1[i] < nums2[j]:
                nums.append(nums1[i])
                i += 1
            else:
                nums.append(nums2[j])
                j += 1
        
        while i < len(nums1):
            nums.append(nums1[i])
            i += 1
        
        while j < len(nums2):
            nums.append(nums2[j])
            j += 1
        
        mid = len(nums) // 2

        if len(nums) % 2 == 0:
            return (nums[mid - 1] + nums[mid]) / 2
        else:
            return nums[mid]
