import random
from PIL import Image, ImageDraw


def generate_maze(h, w, seed=None, loop_factor=0.05):
    """
    h, w — количество ячеек.
    loop_factor — вероятность создавать дополнительные проходы (петли).
                  0.0 = идеальный лабиринт (no loops)
                  0.1 = немного петель
                  0.3 = много петель
    """
    if seed is not None:
        random.seed(seed)

    H = 2 * h + 1
    W = 2 * w + 1
    grid = [['#'] * W for _ in range(H)]

    visited = [[False] * w for _ in range(h)]

    def cell_to_grid(r, c):
        return 2 * r + 1, 2 * c + 1

    # Start pos (top center)
    start_r = 0
    start_c = w // 2

    stack = [(start_r, start_c)]
    visited[start_r][start_c] = True

    gr, gc = cell_to_grid(start_r, start_c)
    grid[gr][gc] = ' '

    dirs = [(-1,0),(1,0),(0,-1),(0,1)]

    while stack:
        r, c = stack[-1]
        neighbors = []

        for dr, dc in dirs:
            nr, nc = r + dr, c + dc
            if 0 <= nr < h and 0 <= nc < w and not visited[nr][nc]:
                neighbors.append((nr, nc, dr, dc))

        if neighbors:
            nr, nc, dr, dc = random.choice(neighbors)

            gr1, gc1 = cell_to_grid(r, c)
            gr2, gc2 = cell_to_grid(nr, nc)
            wr, wc = (gr1 + gr2) // 2, (gc1 + gc2) // 2

            grid[gr2][gc2] = ' '
            grid[wr][wc] = ' '

            visited[nr][nc] = True
            stack.append((nr, nc))
        else:
            stack.pop()

    # --- Add extra loops (remove random walls) ---
    wall_cells = []
    for r in range(1, H-1):
        for c in range(1, W-1):
            if grid[r][c] == '#':
                # ensure it's a wall between two possible passages
                if (grid[r-1][c] == ' ' and grid[r+1][c] == ' ') or \
                   (grid[r][c-1] == ' ' and grid[r][c+1] == ' '):
                    wall_cells.append((r,c))

    num_loops = int(len(wall_cells) * loop_factor)
    for (r, c) in random.sample(wall_cells, num_loops):
        grid[r][c] = ' '

    # entrance/exit
    center = 2*(w//2) + 1
    grid[0][center] = ' '
    grid[-1][center] = ' '

    return [''.join(row) for row in grid]


def save_maze_png(maze_lines, cell_size=20, wall_color=(0,0,0), path="maze.png"):
    """
    Рисует PNG-изображение лабиринта.
    """
    h = len(maze_lines)
    w = len(maze_lines[0])

    img = Image.new("RGB", (w*cell_size, h*cell_size), (255,255,255))
    draw = ImageDraw.Draw(img)

    for y, row in enumerate(maze_lines):
        for x, ch in enumerate(row):
            if ch == '#':
                draw.rectangle(
                    (x*cell_size, y*cell_size, (x+1)*cell_size, (y+1)*cell_size),
                    fill=wall_color
                )

    img.save(path)
    print(f"PNG сохранён как: {path}")


# --- Example ---
if __name__ == "__main__":
    maze = generate_maze(
        h=25,
        w=35,
        seed=42,
        loop_factor=0.1   # <--- добавляем петли
    )

    save_maze_png(maze, cell_size=12, path="maze_loops.png")

    # print to console
    for line in maze:
        print(line)