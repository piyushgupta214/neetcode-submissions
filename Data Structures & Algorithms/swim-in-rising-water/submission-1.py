class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        
        directions = [[0,1], [0,-1], [-1,0], [1,0]]
        ROW = len(grid)
        COL = len(grid[0])
        minHeap = [(grid[0][0], 0, 0)]
        
        
        visited = set()
        visited.add((0,0))
        while minHeap:
            t, r, c = heapq.heappop(minHeap)
            if r == ROW-1 and c == COL-1:
                return t

            for dr, dc in directions:
                nr = r+dr
                nc = c+dc
                if 0 <= nr < ROW and  0 <= nc < COL and (nr, nc) not in visited:
                    visited.add((nr,nc))
                    heapq.heappush(minHeap, (max(t, grid[nr][nc]), nr, nc))

