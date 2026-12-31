import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        heap = [-stone for stone in stones]

        heapq.heapify(heap)

        while len(heap) > 1:

            first = -heapq.heappop(heap)
            second = -heapq.heappop(heap)

            if first != second:

                remaining = first - second

                heapq.heappush(heap, -remaining)

        return -heap[0] if heap else 0