# best way to solve is using 2 heap,
# min and max heap and cut in between, so easy to pick at end - O(1) pick
class MedianFinder:

    def __init__(self):
        self.l = [] # this should be max heap so we can retrieve max element
        self.r = [] # this should be min heap so we can retrieve min element

    def addNum(self, num: int) -> None:
        if self.r and num >= self.r[0]:
            heapq.heappush(self.r, num)
        else:
            heapq.heappush(self.l, -num)

        # balence both left and right now
        if len(self.l) > (len(self.r) + 1):
            # now move the element from left to right
            p = heapq.heappop(self.l)
            heapq.heappush(self.r, -p)

        elif len(self.r) > (len(self.l) + 1):
            # move from right to left
            p = heapq.heappop(self.r)
            heapq.heappush(self.l, -p)

    def findMedian(self) -> float:
        if len(self.l) > len(self.r):
            return -self.l[0]
        elif len(self.r) > len(self.l):
            return self.r[0]
        else:
            # even element 
            return ((-self.l[0]) + self.r[0]) / 2
        