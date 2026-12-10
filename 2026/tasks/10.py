from dataclasses import dataclass, field
from typing import Any
import heapq
import sys

# //////////////////// PARSING & TYPES /////////////////////////

# class PriorityQueue:
#     def __init__(self):
#         self._queue = []
#         self._index = 0

#     def push(self, item, priority):
#         # Use index to maintain FIFO order among same priority items
#         heapq.heappush(self._queue, (priority, self._index, item))
#         self._index += 1

#     def pop(self):
#         return heapq.heappop(self._queue)[-1]

#     def is_empty(self):
#         return len(self._queue) == 0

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

    def __hash__(self):
        return hash((self.x, self.y))

@dataclass
class Sector:
    grid: list[list[str]]
    width: int
    height: int

    robot_postion: Vec2 = field(init=False)
    shelter_position: Vec2 = field(init=False)

    def __post_init__(self):
        for y in range(self.height):
            for x in range(self.width):
                if self.grid[x][y] == "@":
                    self.robot_postion = Vec2(x, y)
                elif self.grid[x][y] == "S":
                    self.shelter_position = Vec2(x, y)

    def is_walkable(self, p: Vec2) -> bool:
        if p.x < 0 or p.x >= self.width or p.y < 0 or p.y >= self.height:
            return False

        return self.grid[p.x][p.y] != "#"

@dataclass
class Region:
    _full_grid: list[list[str]]
    width: int
    height: int
    sectors: list[Sector] = field(init=False, default_factory=list)

    def __post_init__(self):
        num_sectors = self._count_walls() - 1
        sector_width = (self.width - 1) // num_sectors + 1

        for i in range(num_sectors):
            start_x = 1 + (i * (sector_width - 1))
            end_x = sector_width - 2 + (i * (sector_width - 1))

            self._create_sector(start_x, 1, end_x, self.height - 2)

    def _count_walls(self) -> int:
        count = 0
        for x in range(self.width):
            all_walls = True
            for y in range(self.height):
                if self._full_grid[x][y] != "#":
                    all_walls = False
                    break

            if all_walls:
                count += 1

        return count

    def _create_sector(self, start_x: int, start_y: int, end_x: int, end_y: int):
        grid = []
        width = end_x - start_x + 1
        height = end_y - start_y + 1
        for _ in range(width):
            grid.append([None] * height)
    
        for y in range(height):
            for x in range(width):
                grid[x][y] = self._full_grid[start_x + x][start_y + y]

        self.sectors.append(Sector(grid, width, height))


def parse_region(data: str) -> Region:
    lines = data.splitlines()
    width = len(lines[0])
    height = len(lines)

    grid = []
    for _ in range(width):
        grid.append([None] * height)

    for y in range(height):
        for x, c in enumerate(lines[y]):
            grid[x][y] = c

    return Region(grid, width, height)


def parse_input(data: str, part: str) -> list[Region]:
    regions_strs = data.split("\n\n")

    return list(map(parse_region, regions_strs))


# //////////////////// PARTS /////////////////////////

def run_a(data: list[Region]):
    sector = data[0].sectors[0]

    region_totals = []
    for i, region in enumerate(data):
        region_totals.append(0)

        for sector in region.sectors:
            path = find_shortest_path(sector, sector.robot_postion, sector.shelter_position)
            region_totals[i] += len(path) - 1

    # print(region_totals)

    total = 1
    for s in region_totals:
        total *= s

    print(total)

def run_b(data: list[Region]):
    pass


def find_shortest_path(sector: Sector, start: Vec2, goal: Vec2) -> list[Vec2]:
    open_set = set([start])

    came_from = {}

    g_score = {} # Default infinity
    g_score[start] = 0

    f_score = {} # Default infinity
    f_score[start] = heuristic(start, goal)

    while len(open_set) > 0:
        current, _ = min(map(lambda x: (x, lookup_with_default(f_score, x, sys.maxsize)), open_set), key=lambda x: x[1])

        if current == goal:
            return reconstruct(came_from, current)

        open_set.remove(current)
        for n_offset in [Vec2(0, -1), Vec2(0, 1), Vec2(-1, 0), Vec2(1, 0)]:
            n_pos = current + n_offset

            if not sector.is_walkable(n_pos):
                continue

            tentative_g_score = g_score[current] + 1
            if tentative_g_score < lookup_with_default(g_score, n_pos, sys.maxsize):
                came_from[n_pos] = current
                g_score[n_pos] = tentative_g_score
                f_score[n_pos] = tentative_g_score + heuristic(n_pos, goal)

                if n_pos not in open_set:
                    open_set.add(n_pos)

    return []


def heuristic(n: Vec2, goal: Vec2) -> int:
    return abs(goal.x - n.x) + abs(goal.y - n.y)

def lookup_with_default(map: dict[Vec2, int], key: Vec2, default: int) -> int:
    if key not in map:
        return default
    return map[key]

def reconstruct(came_from: dict[Vec2, Vec2], current: Vec2) -> list[Vec2]:
    path = [current]
    while current in came_from:
        current = came_from[current]
        path.insert(0, current)

    return path