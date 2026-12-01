class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for index, num in enumerate(nums):
            hashmap[index] = target - num
        
        for key, value in hashmap.items():
            if value in nums and nums.index(value) != key:
                min_val = min(key, nums.index(value))
                max_val = max(key, nums.index(value))
                return [min_val, max_val]

