with open("map.txt", "r") as f:
    grid = [list(line.rstrip("\n")) for line in f]

rows, cols = len(grid), len(grid[0])
dirs = [[0, 1],[1, 0],[0, -1],[-1, 0]] # right, down, left, up

def square_finder(x: int, y: int) -> int:
    squares = 0
    curlen = 1
    while x + curlen < rows and y + curlen < cols:
        TL = [x,y]
        TR = [x,y+curlen]
        BL = [x+curlen, y]
        BR = [x+curlen, y+curlen]

        corners = [TL,TR,BR,BL]
        for i in range(curlen):
            if all(grid[i][j] == '#' for i,j in corners):
                squares += 1
            corners = [[x + y for x,y in zip(cr, dr)] for cr, dr in zip(corners, dirs)]
        curlen += 1
    return squares

if __name__ == "__main__":
    total = 0
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            total += square_finder(i,j)
    print(total)
        
    

