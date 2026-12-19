class Solution:
    def rob(self, nums: List[int]) -> int:
        rob1, rob2 = 0, nums[0]

        for i in range(1, len(nums)):
            rob1, rob2 = rob2, max(rob2, rob1 + nums[i])

        return rob2