class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxHeap = [-num for num in stones]
        heapq.heapify(maxHeap)

        while len(maxHeap) > 1:
            first,second = heapq.heappop(maxHeap) * -1,heapq.heappop(maxHeap) * -1

            if first ==  second:
                continue
            newStone = abs(first-second) * -1
            heapq.heappush(maxHeap,newStone)
        
        if maxHeap:
            return maxHeap[0] * -1
        else:
            return 0

