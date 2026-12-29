class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        dic = {}
        l, ans, replacements, window_len = 0, 0, 0, 0
        
        for r in range(len(s)):
            char = s[r]
            dic[char] = dic.get(char, 0) + 1

            window_len = r - l + 1
            max_freq = max(dic.values())
            replacements = window_len - max_freq

            while replacements > k:
                dic[s[l]] -= 1
                l += 1

                window_len = r - l + 1
                max_freq = max(dic.values())
                replacements = window_len - max_freq

            ans = max(window_len, ans)

        return ans


            

        

    
        
            

            

