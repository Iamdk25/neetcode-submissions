class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        ans = []
        dic = {}
        for i in nums:
            dic[i] = dic.get(i, 0) + 1

        
        return sorted(dic, key=dic.get, reverse = True)[:k]
        
        









"""
Understand: Given nums return k number of elements from the most frequent element list.

Input: list nums
Output: list ans
"""
        