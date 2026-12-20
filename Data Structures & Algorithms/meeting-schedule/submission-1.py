"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if len(intervals) <= 1:
            return True

        acc = [intervals[0]]

        for i in range(1,len(intervals)):
            for x in acc:
                if not (intervals[i].start >= x.end or intervals[i].end <= x.start):
                    return False
            
            acc.append(intervals[i])

        return True
                    