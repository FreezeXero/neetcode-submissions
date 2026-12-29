class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        nums.sort() #2,3,4,4,5,10,20
        current = 1
        longest = 1
        for i in range(1, len(nums)):
            if nums[i] == nums[i - 1]:
                continue
            elif nums[i] == nums[i - 1] + 1:
                current += 1
                longest = max(longest, current)
                continue
            else:
                current = 1
        return longest
                