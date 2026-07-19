import os
import time
import copy


class Cell:
    def __init__(self):
        self.state = '.'


grid = [
    [Cell() for _ in range(10)] for _ in range(10)
    ]


def check_alive(coords_cell: tuple[int, int]) -> bool:
    x, y = coords_cell
    nb_alives = 0
    neighbors = [(-1, 0),  # gauche
                 (-1, -1),  # bas gauche
                 (0, -1),  # bas
                 (1, -1),  # bas droite
                 (1, 0),  # droite
                 (0, 1),  # haut
                 (1, 1),  # haut droite
                 (-1, 1),  # haut gauche
                 ]

    for coords in neighbors:
        new_x = x + coords[0]
        new_y = y + coords[1]
        if new_x >= len(grid[0]) or new_x < 0 or new_y >= len(grid) or new_y < 0:
            continue
        if grid[new_y][new_x].state == 'A':
            nb_alives += 1

    if grid[y][x].state == 'A':
        if nb_alives == 3 or nb_alives == 2:
            return True
    elif grid[y][x].state == '.':
        if nb_alives == 3:
            return True
    return False


def loop_check():
    global grid

    new_grid = copy.deepcopy(grid)
    for y, i in enumerate(grid):
        for x, j in enumerate(i):
            if grid[y][x].state == 'A':
                if not check_alive((x, y)):
                    new_grid[y][x].state = '.'
            elif grid[y][x].state == '.':
                if check_alive((x, y)):
                    new_grid[y][x].state = 'A'
    grid = copy.deepcopy(new_grid)


def render():
    for i, y in enumerate(grid):
        for j, x in enumerate(grid[i]):
            if grid[i][j].state == 'A':
                print("■", end="")
            else:
                print("□", end="")
        print()


def game_loop():
    os.system('clear')
    loop_check()
    render()
    time.sleep(0.5)


# Block
# grid[4][4].state = 'A'
# grid[4][5].state = 'A'
# grid[5][4].state = 'A'
# grid[5][5].state = 'A'


# Tub
# grid[4][3].state = 'A'
# grid[5][4].state = 'A'
# grid[4][5].state = 'A'
# grid[3][4].state = 'A'

# blinker
# grid[4][3].state = 'A'
# grid[4][4].state = 'A'
# grid[4][5].state = 'A'

# beacon
# grid[3][3].state = 'A'
# grid[3][4].state = 'A'
# grid[4][3].state = 'A'
# grid[4][4].state = 'A'

# grid[5][5].state = 'A'
# grid[5][6].state = 'A'
# grid[6][5].state = 'A'
# grid[6][6].state = 'A'

# glider
grid[0][0].state = 'A'
grid[0][2].state = 'A'

grid[1][1].state = 'A'
grid[1][2].state = 'A'

grid[2][1].state = 'A'

while True:
    game_loop()
