class Solution:
    def rotateTheBox(self, boxGrid: List[List[str]]) -> List[List[str]]:
        rows, cols = len(boxGrid), len(boxGrid[0])
        
        # for each row: move stone to right until hit sth
        for i in range(rows):
            pos = cols - 1
            for j in range(cols - 1, -1, -1):
                if boxGrid[i][j] == "*":
                    pos = j - 1
                elif boxGrid[i][j] == "#":
                    if j != pos:
                        boxGrid[i][pos] = "#"
                        boxGrid[i][j] = "."
                    pos -= 1

        # rotate the box 90 degrees clockwise
        # m*n -> n*m 
        # (i, j) -> (j, m-i-1)
        res = [['.'] * rows for _ in range(cols)]
        
        for i in range(rows):
            for j in range(cols):
                if boxGrid[i][j] == "*":
                    res[j][rows - i - 1] = "*"
                elif boxGrid[i][j] == "#":
                    res[j][rows - i - 1] = "#"
        
        return res

            
        
