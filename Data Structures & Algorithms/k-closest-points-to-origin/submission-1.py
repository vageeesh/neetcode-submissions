import math
import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        # my idea: since you need kclosest, meaning i have to sort the distance and keep, so using min-heap i can do.
        # so i am thinking go thorugh each and compute result and add to min heap
        # then just pop and print. time will be O(N * Log N)

        # started with NLOGN but now optimised it to
        # O(N) - creating first array + O(k*LogN) popping
        # Total O(N + K*log N)

        arr = []
        for each in points:
            res = math.sqrt( (each[0]**2) + (each[1] ** 2))
            # add res to heap
            arr.append([res, each[0], each[1]])
        
        heapq.heapify(arr)

        # now heap is ready.
        # just check and return top k closest
        output_arr = []
        while k:
            key, x, y = heapq.heappop(arr)
            output_arr.append([x,y])
            k -= 1

        return output_arr
