"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        new_intervals = sorted(intervals, key = lambda x: (x.start, x.end))
        print(new_intervals)
        for i in range(1, len(intervals)):
            if new_intervals[i].start < new_intervals[i-1].end:
                return False
        return True