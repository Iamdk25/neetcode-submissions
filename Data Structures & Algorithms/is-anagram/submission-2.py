class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #Sorted
        # return sorted(s) == sorted(t)

        #Dict freq
        # dict_s, dict_t = {}, {}
        # for i in s:
        #     dict_s[i] = dict_s.get(i, 0) + 1
        # for i in t:
        #     dict_t[i] = dict_t.get(i, 0) + 1
        # return dict_s == dict_t

        #Counter
        return False if len(s) != len(t) else Counter(s) == Counter(t)