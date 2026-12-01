from typing import Any
from collections import Counter

# //////////////////// PARSING & TYPES /////////////////////////

def parse_input(data: str, part: str) -> list[int]:
    return list(map(int, data.split("\n")))


# //////////////////// PARTS /////////////////////////

def run_a(data: list[int]):
    counter = Counter(data)
    mc = counter.most_common(3)
    
    product = mc[0][0] * mc[1][0] * mc[2][0]
    
    print(product)

def run_b(data: list[int]):
    counter = Counter(data)
    mc = counter.most_common()
    
    product = mc[-1][0] * mc[-2][0] * mc[-3][0]
    
    print(product)