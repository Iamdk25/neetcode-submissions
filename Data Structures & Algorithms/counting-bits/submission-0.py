class Solution:
    def countBits(self, n: int) -> List[int]:
        i, r = 0, 0
        ans = [0] * (n + 1)
        while i <= n:
            q = i
            while q > 0:
                r = q % 2
                q = q // 2
                
                if r == 1:
                    ans[i] += 1
            i += 1
        return ans


