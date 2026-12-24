class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        
        # solving using minheap

        import heapq
        heapq.heapify(nums)

        while len(nums) > k:
            heapq.heappop(nums)

        return nums[0]