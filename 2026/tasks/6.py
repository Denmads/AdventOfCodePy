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

class LightGrid:
    coords: dict[int, Vec2]
    grid: list[list[int]]
    size: int
    
    def __init__(self, grid: list[list[int]]):
        self.grid = grid
        self.size = len(grid)
        self.__update_coords()
        
    def __update_coords(self):
        self.coords = {}
        for y in range(len(self.grid)):
            for x in range(len(self.grid)):
                self.coords[self.grid[x][y]] = Vec2(x,y)
                
    def __empty_grid(self) -> list[list[int]]:
        grid = []
        for _ in range(self.size):
            grid.append([None] * self.size)
            
        return grid    
            
    def rotate(self) -> LightGrid:
        new_grid = self.__empty_grid()
                
        for y in range(self.size):
            for x in range(self.size):
                new_grid[self.size-1-y][x] = self.grid[x][y]
                
        return LightGrid(new_grid)
        
    def flip_x(self) -> LightGrid:
        new_grid = self.__empty_grid()
        
        for y in range(self.size):
            for x in range(self.size):
                new_grid[self.size-1-x][y] = self.grid[x][y]
                
        return LightGrid(new_grid)
        
    def flip_y(self) -> LightGrid:
        new_grid = self.__empty_grid()
                
        for y in range(self.size):
            for x in range(self.size):
                new_grid[x][self.size-1-y] = self.grid[x][y]
                
        return LightGrid(new_grid)

def parse_input(data: str, part: str) -> dict[int, set[int]]:
    lines = data.split("\n")
    
    connections: dict[int, set[int]] = {}
    for l in lines:
        parts = l.split("-")
        side1 = int(parts[0])
        
        if side1 not in connections:
            connections[side1] = set()
        
        for side2_str in parts[1].split(","):
            side2 = int(side2_str)
            
            if side2 not in connections:
                connections[side2] = set()
            
            connections[side1].add(side2)
            connections[side2].add(side1)
            
    return connections

# //////////////////// PARTS /////////////////////////

def run_a(data: dict[int, set[int]]):
    edge_ids: list[int] = find_edges_and_corners(data)
    
    ring_ids = [*edge_ids]
    outer_ids = set(ring_ids)
    while len(ring_ids) > 1:
        print(len(ring_ids))
        # print(" | ".join(map(str, ring_ids)))
        input()
        ring_ids = find_next_ring(data, ring_ids, outer_ids)
        outer_ids = outer_ids.union(ring_ids)
        
    print(ring_ids[0])
    

def run_b(data: dict[int, set[int]]):
    light_grid = create_grid(data)
    
    grids = [
        light_grid,
        light_grid.flip_x(),
        light_grid.flip_y(),
        light_grid.flip_x().flip_y(),
    ]

    # for y in range(light_grid.size):
    #     for x in range(light_grid.size):
    #         print(f"{light_grid.grid[x][y]} ", end="")
    #     print()
        
    coord_id_1 = Vec2(47,30)
    coord_id_2 = Vec2(29,59)
    coord_id_3 = Vec2(56,35)
    
    result_id = 2026
    
    result = None
    for _ in range(4):
        for i in range(len(grids)):
            cur_grid = grids[i]
            
            offset = coord_id_1 - cur_grid.coords[1]
            
            new_coord_id_2 = cur_grid.coords[2] + offset
            new_coord_id_3 = cur_grid.coords[3] + offset
            
            # for y in range(cur_grid.size):
            #     for x in range(cur_grid.size):
            #         print(f"{cur_grid.grid[x][y]} ", end="")
            #     print()
                
            # print(f"2: {coord_id_2.x},{coord_id_2.y} | {new_coord_id_2.x},{new_coord_id_2.y}")
            # print(f"2: {coord_id_3.x},{coord_id_3.y} | {new_coord_id_3.x},{new_coord_id_3.y}")
            
            # input()
            # print("==================================")
            
            if new_coord_id_2 == coord_id_2 and new_coord_id_3 == coord_id_3:
                result = cur_grid.coords[result_id] + offset
                break
            
            grids[i] = cur_grid.rotate()
        
        if result is not None:
            break
        
    print(f"Result: {result.x},{result.y}")


def find_edges_and_corners(data: dict[int, set[int]]) -> list[int]:
    ids = []
    for id, connections in data.items():
        num_connections = len(connections)
        if num_connections == 3 or num_connections == 2:
            ids.append(id)
            
    return ids

def find_corners(data: dict[int, set[int]]) -> list[int]:
    ids = []
    for id, connections in data.items():
        num_connections = len(connections)
        if num_connections == 2:
            ids.append(id)
            
    return ids
    
def find_next_ring(data: dict[int, set[int]], ring_ids: list[int], outer_ids: set[int]) -> list[int]:
    ids = set()
    
    for id in ring_ids:
        connections = data[id]
        
        [ids.add(x) for x in connections.difference(outer_ids)]
        
    return list(ids)
    
    
def create_grid(data:  dict[int, set[int]]) -> LightGrid:
    edge_lights = find_edges_and_corners(data)
    corner_lights = find_corners(data)
    size = (len(edge_lights) - 4) // 4 + 2
    
    grid = []
    for _ in range(size):
        grid.append([None] * size)
        
    grid[0][0] = corner_lights[0]
    remaining_lights = set(data.keys()).difference(corner_lights[:1])
    
    for y in range(size):
        for x in range(size):
            if x == 0 and y == 0:
                continue
            
            connections, known = find_cell_info(x, y, size, grid)
            ids = find_possible_id(data, remaining_lights, connections, known)
            
            grid[x][y] = ids[0]
            remaining_lights = remaining_lights.difference([ids[0]])
            
    return LightGrid(grid)
            
def find_cell_info(x: int, y: int, size: int, grid: list[list[int]]) -> tuple[int, list[int]]:
    connections = 0
    known = []
    for i, j in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        n_x = x + i
        n_y = y + j
        
        if n_x >= 0 and n_x < size and n_y >= 0 and n_y < size:
            connections += 1
            
            if grid[n_x][n_y] is not None:
                known.append(grid[n_x][n_y])
                
    return connections, known
            
def find_possible_id(data:  dict[int, set[int]], remaining_ids: set[int], num_connections: int, known_connection_ids: list[int]) -> list[int]:
    ids = []
    
    for id in remaining_ids:
        connections = data[id]
        
        if  len(connections) == num_connections and all(map(lambda x: x in connections, known_connection_ids)):
            ids.append(id)
            
    return ids