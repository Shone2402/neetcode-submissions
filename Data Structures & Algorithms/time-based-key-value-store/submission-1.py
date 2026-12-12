from bisect import bisect_left,bisect_right
class TimeMap:

    def __init__(self):
        self.times = defaultdict(list)     # key -> sorted timestamps
        self.vals = defaultdict(list)      # key -> values, parallel to times

    def set(self, key: str, value: str, timestamp: int) -> None:
        # timestamps arrive strictly increasing, so append keeps the list sorted
        self.times[key].append(timestamp)
        self.vals[key].append(value)
        

    def get(self, key: str, timestamp: int) -> str:

        i = bisect_right(self.times[key], timestamp)
        return self.vals[key][i-1] if i else ""

        
