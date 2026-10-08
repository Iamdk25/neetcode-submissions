class Solution:
    def rob(self, nums: List[int]) -> int:
        one_back, two_back, curr = 0, 0, 0

        for i in nums:

            curr = max(one_back, two_back + i)
            two_back = one_back
            one_back = curr
            
        return curr