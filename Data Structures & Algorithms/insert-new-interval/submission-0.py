class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        ans = []
        
        for i in range(len(intervals)):
            if newInterval[0] > intervals[i][1]: #adding intervals that come before
                ans.append(intervals[i])
            elif newInterval[1] < intervals[i][0]: #For adding the start of interval to ans and adding the remaining intervals once the interval has been processed
                ans.append(newInterval)
                ans.extend(intervals [i:])
                return ans
            else:     # Calculating the newInterval start and end in case the interval comes in between
                newInterval[0] = min(newInterval[0], intervals[i][0])
                newInterval[1] = max(newInterval[1], intervals[i][1])

        ans.append(newInterval) #Always adding new interval et the end in case none of the if statement catches it and if the intervals list is empty
        return ans


"""
Input: intervals, newInterval
Output: Ans

Three cases - NewInterval before, newInterval somewhere in the middle, newInterval at the end of intervals
"""
        
        