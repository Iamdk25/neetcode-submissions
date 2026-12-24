class Solution:
    def hammingWeight(self, n: int) -> int:

        r, count = 0, 0
        while n >= 1:
            r = n % 2
            n = n // 2
            if r == 1:
                count += 1
        return count
"""
Understand: Convert int to binary and calculate the total number of 1s.

Input: n(int)
Output: Int
"""