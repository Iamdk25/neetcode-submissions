class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        dict_nums = {}
        for i in range(len(nums)):
            if nums[i] not in dict_nums:
                dict_nums[nums[i]] = i
            elif abs(dict_nums[nums[i]] - i) <= k:
                return True
            else:
                dict_nums[nums[i]] = i
            
        return False