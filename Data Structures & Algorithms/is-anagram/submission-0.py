class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #Sorted
        return sorted(s) == sorted(t)