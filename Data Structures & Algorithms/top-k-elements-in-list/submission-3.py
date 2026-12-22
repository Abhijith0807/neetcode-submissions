class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = {}
        for n in nums:
            if n not in counter:
                counter[n] = 1
            else:
                counter[n] += 1
        heapcounter = [(j*(-1),i) for i,j in counter.items()]
        heapq.heapify(heapcounter)
        res = []
        while k:
            cnt,val = heapq.heappop(heapcounter)
            res.append(val)
            k-=1
        return res
        