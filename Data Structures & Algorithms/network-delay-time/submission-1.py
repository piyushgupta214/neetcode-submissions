class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:

        aList = {}

        for i in range(1, n+1):
            aList[i] = []

        
        for s,d,t in times:
            aList[s].append((t, d))
        print(aList)
        
        shortest = {}
        minHeap = [(0, k)]
        
        while minHeap:
            t1, s1 = heapq.heappop(minHeap)
            
            if s1 in shortest:
                continue
            shortest[s1] = t1

            for t2,s2 in aList[s1]:
                if s2 not in shortest:
                    heapq.heappush(minHeap, (t1+t2, s2))

        return max(shortest.values()) if len(shortest) == n else -1
        # for i in range(1, n+1):
        #    if i not in shortest:
        #         return -1
        
        # return shortest[n]

        