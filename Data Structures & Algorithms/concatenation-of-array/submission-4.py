class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [0] * (n * 2)
        k = 0

        for i in range(len(ans)):
            if k > (n - 1):
                k = 0
            ans[i] = nums[k]
            k += 1
        return ans

