import random 
import os
import time
W, H = 60,25

grid = [[random.choice([0, 1]) for _ in range(W)] for _ in range(H)]

def neighbors(x,y):
    s = 0
    for dy in (-1, 0, 1):
        for dx in (-1,0,1):
            if dx == 0 and dy == 0:
                continue
            nx, ny = x + dx, y + dy
            if 0 <= nx < W and 0 <= ny < H:
                s += grid[ny][nx]
    return s
def step():
    global grid
    new = [[0]*W for _ in range(H)]

    for y in range(H):
        for x in range(W):
            n = neighbors(x,y)

            if grid[y][x] == 1:
                new [y][x] = 1 if n in (2,3,5) else 0
            else:
                new [y][x] = 1 if n in (3,6) else 0
    grid = new

def render():
    os.system("cls" if os.name == "nt" else "clear")
    chars = " .:-=+*#%@"
    for row in grid:
        line = "".join(chars[v * (len(chars) -1)] for v in row)
        print(line)

for _ in range(300):
    render()
    step()
    time.sleep(0.05)