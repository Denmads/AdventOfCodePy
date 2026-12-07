from dataclasses import dataclass, field
from typing import Any
import re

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
class Instruction:
    id: str
    value: Vec2 | None = field(default=None)
    dependencies: list[str] = field(default_factory=list)

    def is_absolute_coord(self) -> bool:
        return self.value is not None and len(self.dependencies) == 0

    def is_relative_coord(self) -> bool:
            return self.value is not None and len(self.dependencies) > 0

    def is_between_coord(self) -> bool:
            return self.value is None and len(self.dependencies) > 0


def parse_coord_instruction(line: str) -> Instruction:
    name, coord_str = line.split(" is at ")

    x, y = list(map(int, coord_str.split(",")))

    return Instruction(name, Vec2(x, y))

def parse_relative_instruction(line: str) -> Instruction:
    name, offset_str, dependency = re.split(" is | from ", line)

    x, y = list(map(int, offset_str.split(",")))

    return Instruction(name, Vec2(x, y), [dependency])

def parse_between_instruction(line: str) -> Instruction:
    name, dependency1, dependency2 = re.split(" is between | and ", line)

    return Instruction(name, dependencies=[dependency1, dependency2])


def parse_input(data: str, part: str) -> tuple[dict[str, Instruction], dict[str, list[Instruction]]]:
    instructions: dict[str, Instruction] = {}
    for l in data.split("\n"):
        i: Instruction
        if "is at" in l:
            i = parse_coord_instruction(l)
        elif "is" in l and "from" in l:
            i = parse_relative_instruction(l)
        elif "is between" in l:
            i = parse_between_instruction(l)

        instructions[i.id] = i

    dependency_dict: dict[str, list[Instruction]] = {}
    for inst in instructions.values():
        for dep in inst.dependencies:
            if dep not in dependency_dict:
                dependency_dict[dep] = []
            dependency_dict[dep].append(inst)

    return instructions, dependency_dict


# //////////////////// PARTS /////////////////////////

def run_a(data: tuple[dict[str, Instruction], dict[str, list[Instruction]]]):
    instructions, dependency_dict = data

    shovel_node = instructions["SHOVEL"]
    node_list = find_instruction_list(instructions, shovel_node)
    end_point = calculate_instruction_list(node_list)

    # for ls in node_list:
    #     print("===ROUND===")
    #     for n in ls:
    #         print(n)

    print(end_point)

def run_b(data: tuple[dict[str, Instruction], dict[str, list[Instruction]]]):
    instructions, dependency_dict = data

    pass


def find_instruction_list(instructions: dict[str, Instruction], target: Instruction) -> list[list[Instruction]]:
    node_list = []

    current = [target]
    while any(current):
        node_list.insert(0, current)
        
        new_nodes = []
        for node in current:
            for dep in node.dependencies:
                new_nodes.append(instructions[dep])

        current = new_nodes

    return node_list

def calculate_instruction_list(instruction_list: list[list[Instruction]]) -> Vec2:
    calculated: dict[str, Vec2] = {}

    for i in range(len(instruction_list)):
        round = instruction_list[i]

        for inst in round:
            if inst.is_absolute_coord():
                calculated[inst.id] = inst.value
            elif inst.is_relative_coord():
                calculated[inst.id] = calculated[inst.dependencies[0]] + inst.value
            elif inst.is_between_coord():
                p1 = calculated[inst.dependencies[0]]
                p2 = calculated[inst.dependencies[1]]
                calculated[inst.id] = Vec2((p1.x + p2.x) / 2, (p1.y + p2.y) / 2)

    return calculated[instruction_list[-1][0].id]