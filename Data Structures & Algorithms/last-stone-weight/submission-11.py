class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        import heapq

        if len(stones) < 2:
            return stones[0]

        de_arr = [-1 * each for each in stones]
        heapq.heapify(de_arr)

        while len(de_arr) > 1:
            # pick highest 2 values
            poped_1 = -(heapq.heappop(de_arr))
            poped_2 = -(heapq.heappop(de_arr))

            if poped_1 != poped_2:
                new_w = poped_1 -  poped_2
                heapq.heappush(de_arr, -new_w)

        if not de_arr:
            return 0

        return -de_arr[0]

