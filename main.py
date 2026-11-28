# Rules:
# A live cell with 2 or 3 live neighbours survives
# A live cell with fewer than 2 live neighbours dies
# A live cell with more than 3 live neighbours dies
# A dead cell with exactly 3 live neighbours comes to life

import random
import time

GRID_SIZE = 20

BLINKER = [
    [".", ".", ".", ".", "."],
    [".", ".", ".", ".", "."],
    [".", "#", "#", "#", "."],
    [".", ".", ".", ".", "."],
    [".", ".", ".", ".", "."],
]

GLIDER = [
    [".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", "#", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", "#", ".", ".", ".", ".", ".", "."],
    [".", "#", "#", "#", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
]

GLIDER_BLOCK_CYCLE = [
    [".", ".", ".", ".", ".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", "#", "#", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", "#", "#", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", "#", ".", ".", "#", ".", ".", ".", ".", "."],
    [".", ".", ".", "#", ".", "#", ".", ".", "#", ".", "#", ".", ".", "."],
    [".", ".", ".", ".", "#", "#", ".", ".", "#", "#", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
]

def gen_dead_grid(grid_size: int=GRID_SIZE) -> list:
    output = []
    for i in range(grid_size):
        output.append(["." for j in range(grid_size)])

    return output

def populate_grid(grid_size: int=GRID_SIZE) -> list:
    output = gen_dead_grid(grid_size)

    for i in range(grid_size):
        for j in range(grid_size):
            output[i][j] = "#" if random.random() < 0.25 else "."

    return output

def print_grid(grid: list) -> None:
    for row in grid:
        print("  ".join(row))

def count_neighbours(row: int, col: int, grid: list) -> int:
    count = 0
    grid_size = len(grid)
    if row != 0 and grid[row - 1][col] == "#":
        count += 1
    if row != grid_size - 1 and grid[row + 1][col] == "#":
        count += 1
    if col != 0 and grid[row][col - 1] == "#":
        count += 1
    if col != grid_size - 1 and grid[row][col + 1] == "#":
        count += 1
    if row != 0 and col != 0 and grid[row - 1][col - 1] == "#":
        count += 1
    if row != grid_size - 1 and col != grid_size - 1 and grid[row + 1][col + 1] == "#":
        count += 1
    if row != 0 and col != grid_size - 1 and grid[row - 1][col + 1] == "#":
        count += 1
    if row != grid_size - 1 and col != 0 and grid[row + 1][col - 1] == "#":
        count += 1

    return count

def update_grid(grid: list) -> list:
    grid_size = len(grid)
    new_grid = gen_dead_grid(grid_size)
    for i in range(grid_size):
        for j in range(grid_size):
            neighbours = count_neighbours(i, j, grid)
            if neighbours < 2:
                new_grid[i][j] = "."
            elif neighbours in (2, 3) and grid[i][j] == "#":
                new_grid[i][j] = "#"
            elif neighbours == 3 and grid[i][j] == ".":
                new_grid[i][j] = "#"
            elif neighbours < 3:
                new_grid[i][j] = "."

    return new_grid



def main():
    grid = populate_grid(GRID_SIZE)
    print_grid(grid)
    time.sleep(1)
    print("\n")
    while True:
        old_grid = grid
        grid = update_grid(grid)
        print_grid(grid)
        time.sleep(1)
        print("\n")
        if grid == old_grid:
            return


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nGoodbye!")




