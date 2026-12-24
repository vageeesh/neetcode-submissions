import math
import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        # my idea: since you need kclosest, meaning i have to sort the distance and keep, so using min-heap i can do.
        # so i am thinking go thorugh each and compute result and add to min heap
        # then just pop and print. time will be O(N * Log N)

        arr = []
        heapq.heapify(arr)

        for each in points:
            res = math.sqrt( (each[0]**2) + (each[1] ** 2))

            # add res to heap
            to_add_res = (res, [each[0], each[1]])
            heapq.heappush(arr, to_add_res)

        # now heap is ready.
        # just check and return top k closest
        output_arr = []
        while k:
            key, res = heapq.heappop(arr)
            output_arr.append(res)
            k -= 1

        return output_arr
