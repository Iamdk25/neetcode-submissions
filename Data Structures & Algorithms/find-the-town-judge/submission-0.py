class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        dic, woke = {}, {}
        if n == 1 :
            return 1
        elif len(trust) == 0:
            return -1
        
        for i in range(len(trust)):
            dic[trust[i][1]] = dic.get(trust[i][1], 0) + 1      #How many people trust the person in key
            woke[trust[i][0]] = woke.get(trust[i][0], 0) + 1    #How many people each person trust
        
        town_judge, followers = max(dic.items(), key = lambda x: x[1])
        for i in woke:
            if town_judge in woke or followers < (n - 1):
                return -1
            else:
                return town_judge