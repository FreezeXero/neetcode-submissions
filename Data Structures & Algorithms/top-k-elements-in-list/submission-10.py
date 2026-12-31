class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        result = []

        for num in nums:
            count[num] = count.get(num, 0) + 1
        
        buckets = [[] for i in range(len(nums) + 1)]

        for c in count:
            buckets[count[c]].append(c)
        
        for bucket in reversed(buckets):
            for val in bucket:
                result.append(val)
                if len(result) == k:
                    return result

        