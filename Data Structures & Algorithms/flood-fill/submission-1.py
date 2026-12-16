from collections import deque
class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        queue = deque()
        queue.append((sr,sc))
        original_color = image[sr][sc]
        visited = set()
        while len(queue) > 0:
            r,c = queue.popleft()
            print(r,c)
            if (r,c) in visited or r < 0 or r >= len(image) or c < 0 or c >= len(image[r]):
                continue
            if image[r][c] == original_color:
                image[r][c] = color
                queue.append((r+1,c))
                queue.append((r-1,c))
                queue.append((r,c+1))
                queue.append((r,c-1))
            visited.add((r,c))
        return image
        
        