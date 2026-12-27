"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key=lambda x: x.start)
        for i in range(1, len(intervals)):
            if intervals[i-1].end <= intervals[i].start:
                continue
            else:
                return False

        return True




"""
Understand: Given the list intervals we have to find if there is a time conflict in the intervals provided or not and return as boolean.
Input: intervals list
Output: Boolean (True, False)
"""