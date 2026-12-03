class CountSquares:

    def __init__(self):
        self.storage = defaultdict(int)
        self.pts= []

    def add(self, point: List[int]) -> None:
        self.storage[tuple(point)] += 1 
        self.pts.append(point)

    def count(self, point: List[int]) -> int:
        res = 0
        px, py = point
        for x, y in self.pts:
            if abs(px - x) != abs(py - y) or x == px or y == py:
                continue
            
            res += self.storage[(x, py)] * self.storage[(px, y)]
        return res