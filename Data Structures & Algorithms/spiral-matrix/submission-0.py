class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        res = [matrix[0][0]]
        m = len(matrix)
        n = len(matrix[0])
        x = y = 0
        directions = {'r':[1,0],'d':[0,1],'l':[-1,0],'u':[0,-1]}
        dirs = list(directions.keys())

        top = -1
        bottom= m
        left = -1
        right = n

        counter = -1
        while len(res) < m*n:
            counter = (counter +1)%4
            
            direction = dirs[counter]

            dx = directions[direction][0] + x
            dy = directions[direction][1] + y
            while len(res) < m*n and top < dy < bottom and left < dx < right:
                x = dx
                y = dy
                res.append(matrix[y][x])

                dx = directions[direction][0] + x
                dy = directions[direction][1] + y

            if dx == right:
                top = y
            elif dy == bottom:
                right = x
            elif dx == left:
                bottom = y
            else:
                left = x
        return res
            
            