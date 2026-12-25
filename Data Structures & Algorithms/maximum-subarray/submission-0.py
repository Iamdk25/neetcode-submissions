class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        curr_max = nums[0]
        main_max = nums[0]

        for i in range(1, len(nums)):
            curr_max = max(nums[i], nums[i] + curr_max)
            main_max = max(curr_max, main_max)
        
        return main_max