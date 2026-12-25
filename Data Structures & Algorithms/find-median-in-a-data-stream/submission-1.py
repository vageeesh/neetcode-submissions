class MedianFinder:
    import heapq

    def __init__(self):
        self.arr = []
        

    def addNum(self, num: int) -> None:
        # min heap
        # heapq.heappush(self.arr, num)

        self.arr.append(num)
        self.arr.sort()

    def findMedian(self) -> float:
        if len(self.arr) % 2 == 0:
            # even
            
            mid = (len(self.arr) // 2)
            res = ((self.arr[mid] + self.arr[mid- 1]) / 2)
            return res
        else:
            # odd
            # find mid
            mid = (len(self.arr) // 2)
            return self.arr[mid]
        
        