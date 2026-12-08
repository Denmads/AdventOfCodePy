from typing import Any

# //////////////////// PARSING & TYPES /////////////////////////

def parse_input(data: str, part: str) -> tuple[str, int, int]:
    lines = data.split("\n")

    seed = lines[0][6:]
    pw_start = int(lines[1][16:])
    pw_length = int(lines[2][17:])

    return seed, pw_start, pw_length


# //////////////////// PARTS /////////////////////////

def run_a(data: tuple[str, int, int]):
    seed, pw_start, pw_length = data

    pw_str = seed
    iteration = 0
    while len(pw_str) < pw_start+pw_length:
        pw_str = generate_next_pw(pw_str, iteration)
        iteration += 1
    print(pw_str)
    print(pw_str[pw_start-1:pw_start+pw_length-1])

def run_b(data: tuple[str, int, int]):
    seed, pw_start, pw_length = data
    pw_start = pw_start + 100_000_000_000_000

    seed_len = len(seed)
    i = 0

    while seed_len < pw_start + pw_length:
        seed_len += (i+1)
        i += 1

    print(pw_start)
    print(i)
    print(seed_len)

    offset_from_end = seed_len - (pw_start+pw_length)
    new_pw_start = i + offset_from_end

    seed_len = len(seed)
    i = 0
    
    while seed_len < new_pw_start + pw_length:
        seed_len += (i+1)
        i += 1

    print("===========")
    print(new_pw_start)
    print(i)
    print(seed_len)

    offset_from_end = seed_len - (new_pw_start+pw_length)
    new_new_pw_start = i + offset_from_end
    print("===========")
    print(new_new_pw_start)

    pw_str = seed
    iteration = 0
    while len(pw_str) < new_new_pw_start+pw_length:
        pw_str = generate_next_pw(pw_str, iteration)
        iteration += 1
    # print(pw_str)
    print(pw_str[new_new_pw_start-1:new_new_pw_start+pw_length-1])



def generate_next_pw(prev: str, i: int) -> str:
    return prev + "".join(reversed(prev[i:i+i+1]))