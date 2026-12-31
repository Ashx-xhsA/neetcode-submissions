class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        res = [matrix[0][0]]
        m = len(matrix)
        n = len(matrix[0])
        x = y = 0
        directions = [(1,0),(0,1),(-1,0),(0,-1)]

        top = -1
        bottom= m
        left = -1
        right = n

        counter = -1
        while len(res) < m*n:
            counter = (counter +1)%4
            
            dx, dy = directions[counter]
            while len(res) < m*n and top < y+dy < bottom and left < x+dx < right:
                x = dx +x
                y = dy +y
                res.append(matrix[y][x])

            if dx  == 1:
                top = y
            elif dy == 1:
                right = x
            elif dx == -1:
                bottom = y
            else:
                left = x
        return res
            
            