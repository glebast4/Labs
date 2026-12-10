import tkinter as tk
import time

maze = [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 0, 3, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1],
        [1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1],
        [1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 0],
        [1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1],
        [1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1],
        [1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1]]
free, wall, agent, visited = 0, 1, 3, 2
rows, cols = len(maze), len(maze[0])
cell = 40
colors = {free: "white", wall: "black", agent: "blue", visited: "grey"}
dead = []

window = tk.Tk()
canvas = tk.Canvas(window, width=cols*cell, height=rows*cell)
canvas.pack()

def draw(r, c):
    canvas.delete("all")
    for i in range(rows):
        for j in range(cols):
            color = colors[maze[i][j]]
            if (i, j) in dead:
                color = "yellow"
            canvas.create_rectangle(j*cell, i*cell, (j+1)*cell, (i+1)*cell, fill=color)
    canvas.create_oval(c*cell+5, r*cell+5, (c+1)*cell-5, (r+1)*cell-5, fill="blue")
    window.update()
    time.sleep(0.2)

def dfs(r, c):
    if maze[r][c] == free:
        maze[r][c] = visited
    draw(r, c)
    if r == 0 or r == rows - 1 or c == 0 or c == cols - 1:
        return True
    for x, y in [(r, c-1), (r-1, c), (r, c+1), (r+1, c)]: #влево вверх вправо вниз
        if maze[x][y] == free:
            if dfs(x, y):
                return True
            draw(r, c)
    dead.append((r, c))
    draw(r, c)
    return False

for r, row in enumerate(maze):
    if agent in row:
        found = dfs(r, row.index(agent))
        window.title("Выход найден" if found else "Выхода нет")
        break
window.mainloop()