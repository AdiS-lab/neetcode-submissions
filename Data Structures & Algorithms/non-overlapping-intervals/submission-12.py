class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        new_intervals = sorted(intervals, key=lambda x: (x[0], x[1]))
        print(new_intervals)
        if len(intervals) == 1:
            return 0
        
        count = 0
    
        end = new_intervals[0][1]
        print(f"{end=}")

        for i in range(1, len(new_intervals)):
            new_start, new_end = new_intervals[i][0], new_intervals[i][1]
            if new_start < end:
                count += 1
                end = min(new_end, end)
            else:
                end = new_end
        print(f"{end=}")

        return count



# 1. does sorting handle it all?

        