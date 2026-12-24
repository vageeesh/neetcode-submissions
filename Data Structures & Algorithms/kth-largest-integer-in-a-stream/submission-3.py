# Using heap log(N) solution

import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        
        self.h = [-1 * each for each in nums]
        self.index = k

        heapq.heapify(self.h)

    def add(self, val: int) -> int:
        heapq.heappush(self.h, -val)

        poped_list = []
        c = 0
        while c < self.index:
            r = heapq.heappop(self.h)
            poped_list.append(r)
            c += 1

        for each in poped_list:
            heapq.heappush(self.h, each)

        return -r

        
