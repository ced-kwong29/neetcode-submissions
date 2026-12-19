class Solution:
    def rob(self, nums: List[int]) -> int:
        total = len(nums)
        if total <= 2:
            return max(nums)

        def helper(nums):
            rob1, rob2 = 0, 0

            for n in nums:
                rob1, rob2  = rob2, max(rob2, rob1 + n)

            return rob2

        return max(helper(nums[:total - 1]), helper(nums[1:]))