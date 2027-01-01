class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort() # [-4, -1, -1, 0, 1, 2]
        seen = set()
        for i in range(len(nums)):
            left = i + 1
            right = len(nums) - 1
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                total_num = (nums[i], nums[left], nums[right])
                if total == 0:
                    seen.add(total_num)
                    left += 1
                    right -= 1
                elif total < 0:
                    left += 1
                elif total > 0:
                    right -= 1

        return [list(t) for t in seen]












        