# Using heap log(N) solution
# Idea : keep only heap of size kth from lest and that 1st value will become answer

import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        
        self.h = nums
        self.index = k
        heapq.heapify(self.h)

        # now since we have to find out kth largest element from last, keep only those k elements and always first element will be answer
        while len(self.h) > self.index:
            heapq.heappop(self.h)

    def add(self, val: int) -> int:
        heapq.heappush(self.h, val)

        while len(self.h) > self.index:
            heapq.heappop(self.h)

        return self.h[0]

        
