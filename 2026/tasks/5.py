from dataclasses import dataclass
from typing import Any, Callable

# //////////////////// PARSING & TYPES /////////////////////////

@dataclass
class Node:
    display: int
    buttons: list[Callable[[int], int]]

# Button functions
def btn_append(input_value: int, btn_value: str) -> int:
    if input_value == 0:
        return int(btn_value)
    return int(str(input_value) + btn_value)

def btn_multiply(input_value: int, btn_value: int) -> int:
    return input_value * btn_value

def btn_divide(input_value: int, btn_value: int) -> int:
    return input_value // btn_value

def btn_replace(input_value: int, target: str, new: str) -> int:
    value_str = str(input_value)
    return int(value_str.replace(target, new))

def btn_octal(input_value: int) -> int:
    return int(format(input_value, 'o'))

def btn_backspace(input_value: int) -> int:
    if len(str(input_value)) == 1:
        return 0
    
    return int(str(input_value)[:-1])


def parse_button(txt: str) -> Callable[[int], int]:
    content: str = txt[1:-1]
    
    if "*" in content:
        return lambda x: btn_multiply(x, int(content[1:]))
    elif "/" in content:
        return lambda x: btn_divide(x, int(content[1:]))
    elif "->" in content:
        parts = content.split("->")
        return lambda x: btn_replace(x, *parts)
    elif content == "oct":
        return btn_octal
    elif content == "bksp":
        return btn_backspace
    else:
        return lambda x: btn_append(x, content)


def parse_input(data: str, part: str) -> list[Callable[[int], int]]:
    buttons: list[Callable[[int], int]]
    
    button_strs = data.split(" ")
    buttons = [parse_button(x) for x in button_strs]
    
    return buttons


# //////////////////// PARTS /////////////////////////

def run_a(data: list[Callable[[int], int]]):
    observed_numbers: set = set()
    
    for btn1 in data:
        for btn2 in data:
            for btn3 in data:
                value = btn3(btn2(btn1(0)))
                observed_numbers.add(value)
                
    print(sum(list(observed_numbers)))

def run_b(data: list[Callable[[int], int]]):
    observed_numbers: set = set()
        
    nodes: list[Node] = [
        Node(0, data)
    ]
    
    while len(nodes) > 0:
        # print("NODES")
        # [print(x) for x in nodes]
        # input()
        node = nodes.pop(0)
        new_nodes = calculate_next_nodes(node.display, node.buttons, observed_numbers)

        for n in new_nodes:
            observed_numbers.add(n.display)
            
        nodes = nodes + new_nodes
    
    print(sum(list(observed_numbers)))
   
   
def calculate_next_nodes(display: int, btns: list[Callable[[int], int]], observed: set) -> list[Node]:
    calculated_nodes: list[Node] = []
    
    for i in range(len(btns)):
        btn = btns[i]
        result = apply_button(btn, display)
        
        if result != display and result not in observed:
            calculated_nodes.append(Node(result, btns))
    
    return calculated_nodes
    
def apply_button(btn: Callable[[int], int], input: int) -> int:
    result = btn(input)
    
    if result > 9999:
        return input
    
    return result