class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        N = len(grid)
        q = [[grid[0][0],0,0]]
        heapq.heapify(q)
        visit = set()
        directions = ((1,0),(-1,0),(0,1),(0,-1))
        while q:
            height,r,c = heapq.heappop(q)
            if (r,c) in visit:
                continue
            visit.add((r,c))
            if r == N-1 and c == N-1:
                return height
            
            for dr,dc in directions:
                tr,tc = r+dr,c+dc
                if (0<=tr<N and 0<=tc<N) and (tr,tc) not in visit:
                    heapq.heappush(q,(max(height,grid[tr][tc]),tr,tc))
        
            