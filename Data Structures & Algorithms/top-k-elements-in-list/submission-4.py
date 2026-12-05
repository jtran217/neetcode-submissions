class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {} # num:freq
        for num in nums:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1
        
        minHeap = []
        heapq.heapify(minHeap)

        for key,value in freq.items():
            heapq.heappush(minHeap,(value,key))
            if len(minHeap) > k:
                heapq.heappop(minHeap)
        res = []

        for i in range(k):
            res.append(heapq.heappop(minHeap)[1])
        return res
        

