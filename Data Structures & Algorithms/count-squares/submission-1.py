class CountSquares:

    def __init__(self):
        self.hashMap = {}

    def add(self, point: List[int]) -> None:
        p = (point[0], point[1])
        self.hashMap[p] = 1 + self.hashMap.get(p, 0)

    def count(self, point: List[int]) -> int:
        ans = 0
        px,py = point[0], point[1]
        for cor, cur in self.hashMap.items():
            x,y = cor[0], cor[1]
            if abs(px-x) != abs(py-y) or x == px:
                continue
            if (px,y) in self.hashMap and (x,py) in self.hashMap:
                ans += cur*self.hashMap[(px,y)]*self.hashMap[(x,py)]
        return ans