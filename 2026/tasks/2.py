from typing import Any
from collections import Counter

# //////////////////// PARSING & TYPES /////////////////////////

jump_dists: dict[str, dict[str, int]] = {}

def generate_jump_dict():
    order = "roygbv"

    for _ in order:
        from_node = order[0]
        jump_order = order[1:] + order[0]
        jump_dists[from_node] = {}

        for i in range(len(jump_order)):
            to_node = jump_order[i]
            jump_dists[from_node][to_node] = i + 1

        order = jump_order

def parse_input(data: str, part: str) -> list[str]:
    generate_jump_dict()

    if part == "a":
        return data
    elif part == "b":
        letters = list(data)
        letter_counter = Counter(letters)
        mc = letter_counter.most_common()

        best_order = "rvbgyo"
        output = []
        for n in best_order:
            try:
                info = list(filter(lambda x: x[0] == n, mc))[0]
                output = output + ([n] * info[1])
            except:
                pass

        return output


# //////////////////// PARTS /////////////////////////

def run_a(data: str):
    current = "r"
    dist = 0

    for next in data:
        dist += jump_dists[current][next]
        current = next

    print(dist)

def run_b(data: list[str]):
    current = "r"
    dist = 0

    for next in data:
        dist += jump_dists[current][next]
        current = next

    print(dist)