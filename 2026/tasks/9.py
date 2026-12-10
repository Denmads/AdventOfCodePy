from dataclasses import dataclass
from typing import Any

# //////////////////// PARSING & TYPES /////////////////////////

@dataclass
class Vec2:
    x: int
    y: int
    
    def __add__(self, other):
        return Vec2(self.x + other.x, self.y + other.y)
    
    def __sub__(self, other):
        return Vec2(self.x - other.x, self.y - other.y)
    
    def __eq__(self, value):
        return self.x == value.x and self.y == value.y

@dataclass
class Direction:
    index: int
    offset: Vec2

UP = Direction(0, Vec2(0, -1))
RIGHT = Direction(1, Vec2(1, 0))
DOWN = Direction(2, Vec2(0, 1))
LEFT = Direction(3, Vec2(-1, 0))

DIRECTIONS = [UP, RIGHT, DOWN, LEFT]

def inverse_dir(dir: Direction) -> Direction:
    if dir == UP:
        return DOWN
    elif dir == DOWN:
        return UP
    elif dir == LEFT:
        return RIGHT
    elif dir == RIGHT:
        return LEFT

@dataclass
class Trace:
    char: str
    print_time: int
    connections: list[bool] # U, R, D, L

OBSTRUCTION = Trace("#", 0, [False] * 4)
VERTICAL = Trace("|", 2, [True, False, True, False])
HORIZONTAL = Trace("-", 3, [False, True, False, True])
TL_CORNER = Trace("F", 5, [False, True, True, False])
TR_CORNER = Trace("7", 7, [False, False, True, True])
BL_CORNER = Trace("L", 11, [True, True, False, False])
BR_CORNER = Trace("J", 13, [True, False, False, True])

ALL_TRACES = [VERTICAL, HORIZONTAL, TL_CORNER, TR_CORNER, BL_CORNER, BR_CORNER]

@dataclass
class Grid:
    grid: list[list[Trace]]
    width: int
    height: int

    def is_damaged_trace(self, x: int, y: int) -> bool:
        return self.grid[x][y] is None

    def is_trace(self, x: int, y: int) -> bool:
            return self.grid[x][y] is not None and self.grid[x][y] != OBSTRUCTION

    def can_cell_connect_known(self, x: int, y: int, dir: Direction) -> int:
        
        target_x = x + dir.offset.x
        target_y = y + dir.offset.y

        if target_x < 0 or target_x >= self.width or target_y < 0 or target_y >= self.height:
            return 0

        if self.grid[target_x][target_y] is None:
            return 1

        return 2 if self.grid[target_x][target_y].connections[inverse_dir(dir).index] else 0

    def print(self):
        for y in range(self.height):
            for x in range(self.width):
                print(self.grid[x][y].char if self.grid[x][y] is not None else ".", end="")
    
            print()

def empty_grid(data: str) -> list[list[None]]:
    lines = data.split("\n")
    height = len(lines)
    width = len(lines[0])

    grid = []
    for _ in range(height):
        grid.append([None] * width)

    return grid

def get_trace(c: str) -> Trace:
    if c == "#":
        return OBSTRUCTION
    elif c == "|":
        return VERTICAL
    elif c == "-":
        return HORIZONTAL
    elif c == "F":
        return TL_CORNER
    elif c == "7":
        return TR_CORNER
    elif c == "L":
        return BL_CORNER
    elif c == "J":
        return BR_CORNER

def parse_input(data: str, part: str) -> Grid:
    parsed_grid = empty_grid(data)
    lines = data.split("\n")

    for y in range(len(lines)):
        line = list(lines[y])
        for x in range(len(line)):
            parsed_grid[x][y] = get_trace(line[x]) if x != "." else None

    return Grid(parsed_grid, len(parsed_grid), len(parsed_grid[0]))


# //////////////////// PARTS /////////////////////////

def run_a(grid: Grid):
    infered = True
    while infered:
        infered = try_infer_traces(grid)

    grid.print()

    total = 0
    damaged = 0
    for y in range(grid.height):
        for x in range(grid.width):
            if grid.is_damaged_trace(x, y):
                damaged += 1

            if not grid.is_trace(x, y):
                continue

            position_factor = 1 + y + (x * 1000)
            total += position_factor * grid.grid[x][y].print_time

    print(damaged)
    print(total)

def run_b(data: Grid):
    pass


def try_infer_traces(grid: Grid) -> bool:
    infered = False

    for y in range(grid.height):
        for x in range(grid.width):
            if not grid.is_damaged_trace(x, y):
                continue

            can_connect = [grid.can_cell_connect_known(x, y, dir) for dir in DIRECTIONS]
            can_connect = keep_max(can_connect)
            
            if sum(can_connect) != 2:
                continue

            trace = find_trace_match(can_connect)
            grid.grid[x][y] = trace

            infered = True

    return infered

def keep_max(connects: list[int]) -> list[bool]:
    mx = max(connects)
    mx_count = connects.count(mx)

    if mx_count > 1:
        return list(map(lambda x: x == mx, connects))
    else:
        return list(map(bool, connects))

def find_trace_match(connections: list[bool]) -> Trace:
    for trace in ALL_TRACES:
        if trace.connections == connections:
            return trace

    return None