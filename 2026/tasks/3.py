from dataclasses import dataclass, field
from math import cos, sin, pi
from typing import Any

# //////////////////// PARSING & TYPES /////////////////////////
@dataclass
class Vec2:
    x: int
    y: int

    def rotate(self, angle: float) -> Vec2:
        angle_rad = angle * (pi/180)

        rot_x = cos(angle_rad) * self.x - sin(angle_rad) * self.y
        rot_y = sin(angle_rad) * self.x + cos(angle_rad) * self.y

        return Vec2(round(rot_x), round(rot_y))

    def __add__(self, other) -> Vec2:
        if type(other) is not Vec2:
            raise Exception("Addition not allowed")

        return Vec2(self.x + other.x, self.y + other.y)

@dataclass
class Forest:
    tree_map: list[list[bool]]

    def size(self) -> int:
        return len(self.tree_map)

    def is_tree(self, x, y) -> bool:
        if x < 0 or x >= len(self.tree_map) or y < 0 or y >= len(self.tree_map):
            return False

        return self.tree_map[x][y]

    def is_square(self, x, y, size) -> bool:
        tree_tl = self.tree_map[x][y]
        tree_tr = self.tree_map[x+size][y]
        tree_bl = self.tree_map[x][y+size]
        tree_br = self.tree_map[x+size][y+size]

        return tree_tl and tree_tr and tree_bl and tree_br

    def all_tree_locations(self) -> list[Vec2]:
        locations = []

        for x, v in enumerate(self.tree_map):
            for y, is_tree in enumerate(v):
                if is_tree:
                    locations.append(Vec2(x, y))

        return locations

    def print(self):
        for x, v in enumerate(self.tree_map):
            for y, is_tree in enumerate(v):
                print("#" if self.tree_map[x][y] else ".", end="")

            print()


def parse_input(data: str, part: str) -> Forest:
    lines = data.split("\n")
    t_map = list(map(lambda l: list(map(lambda p: p == "#", list(l))), lines))

    return Forest(t_map)

# //////////////////// PARTS /////////////////////////

def run_a(forrest: Forest):
    forrest_size = forrest.size()

    count = 0
    for s in range(1, forrest_size):
        for x in range(0, forrest_size - s):
            for y in range(0 ,forrest_size - s):
                if forrest.is_square(x, y ,s):
                    count += 1

    print(count)

def run_b(forrest: Forest):
    #forrest.print()

    square_count = 0
    all_trees = forrest.all_tree_locations()

    for i in range(len(all_trees)):
        for j in range(i + 1, len(all_trees)):
            t1 = all_trees[i]
            t2 = all_trees[j]

            x_diff = t2.x - t1.x
            y_diff = t2.y - t1.y

            #print(f"DIFF {x_diff},{y_diff}")
            if x_diff > 0 and y_diff >= 0 and is_square(forrest, t1, x_diff, y_diff):
                #print(f"{t1.x},{t1.y} | {x_diff},{y_diff}")
                #print(f"t1: {t1.x},{t1.y} | t2: {t2.x},{t2.y}")
                square_count += 1

    print(square_count)

def is_square(forrest: Forest, top_left_tree: Vec2, x_diff: int, y_diff: int) -> bool:
    # print("============================")
    new_corner = top_left_tree
    # print(f"TLC {new_corner.x},{new_corner.y}")
    translate = Vec2(x_diff, y_diff)
    for _ in range(3):
        new_corner = new_corner + translate
        # print(f"NC {new_corner.x},{new_corner.y}")
        if not forrest.is_tree(new_corner.x, new_corner.y):
            return False

        translate = translate.rotate(90)

    return True