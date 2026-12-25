class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        d = {}
        for each in tasks:
            if each in d:
                d[each] -= 1
            else:
                d[each] = -1

        d_val = list(d.values())

        from collections import deque
        import heapq
        heapq.heapify(d_val)

        t = 0
        q = deque()

        while d_val or q:
            # increase time
            t += 1

            if d_val:
                p = heapq.heappop(d_val)

                # decrement, but since store negetive adding 1
                p += 1

                if p:
                    q.append((p, t+n))


            # pop from queue
            if q and q[0][1] == t:
                poped_value = q.popleft()
                heapq.heappush(d_val, poped_value[0])

        return t

