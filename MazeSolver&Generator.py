import random

WIDTH = 10
HEIGHT = 10

maze = [["#"] * WIDTH for _ in range(HEIGHT)]


def generate_maze(x, y):
    directions = [(2,0),(-2,0),(0,2),(0,-2)]
    random.shuffle(directions)

    maze[y][x] = " "

    for dx, dy in directions:
        nx = x + dx
        ny = y + dy

        if 0 <= nx < WIDTH and 0 <= ny < HEIGHT and maze[ny][nx] == "#":
            maze[y + dy//2][x + dx//2] = " "
            generate_maze(nx, ny)


def print_maze():
    for row in maze:
        print("".join(row))


def solve_maze(x, y, visited):

    if (x, y) == (WIDTH-2, HEIGHT-2):
        maze[y][x] = "*"
        return True

    if x < 0 or y < 0 or x >= WIDTH or y >= HEIGHT:
        return False

    if maze[y][x] == "#" or (x, y) in visited:
        return False

    visited.add((x, y))

    maze[y][x] = "*"

    if (solve_maze(x+1, y, visited) or
        solve_maze(x-1, y, visited) or
        solve_maze(x, y+1, visited) or
        solve_maze(x, y-1, visited)):
        return True

    maze[y][x] = " "
    return False


generate_maze(1,1)

print("Generated Maze:\n")
print_maze()

print("\nSolved Maze:\n")

solve_maze(1,1,set())

print_maze()
