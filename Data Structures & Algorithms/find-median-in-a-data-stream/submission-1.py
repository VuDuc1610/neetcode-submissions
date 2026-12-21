class MedianFinder:

    def __init__(self):
        self.small, self.big = [],[]

    def addNum(self, num: int) -> None:
        heapq.heappush(self.small, -num)
        if self.big and -self.small[0] > self.big[0]:
            tmp = heapq.heappop(self.small)
            heapq.heappush(self.big, -tmp)
        if len(self.small) > len(self.big) + 1:
            tmp = heapq.heappop(self.small)
            heapq.heappush(self.big, -tmp)
        if len(self.big) > len(self.small):
            tmp = heapq.heappop(self.big)
            heapq.heappush(self.small, -tmp)

    def findMedian(self) -> float:
        if len(self.small) > len(self.big):
            return -self.small[0]
        else:
            return (-self.small[0]+self.big[0])/2
        