class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.s = k
        self.arr = nums
        self.arr.sort()

    def add(self, val: int) -> int:
        self.arr.append(val)
        self.arr.sort()
        return self.arr[-self.s]


        
