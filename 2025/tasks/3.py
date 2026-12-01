from typing import Any

# //////////////////// PARSING & TYPES /////////////////////////

def parse_input(data: str, part: str) -> list[str]:
    return data.split("\n")


# //////////////////// PARTS /////////////////////////

def run_a(data: list[str]):
    total = 0
    
    for line in data:
        largest = -1
        largest_index = -1
        for i in range(len(line)-1):
            val = int(line[i])
            
            if val > largest:
                largest = val
                largest_index = i
        
        second_largest = -1
        second_largest_index = -1
        for i in range(largest_index + 1, len(line)):
            val = int(line[i])
            
            if val > second_largest:
                second_largest = val
                second_largest_index = i
                
        val = int(line[largest_index] + line[second_largest_index])
        total += val
        
    print(f"Total: {total}")

def run_b(data: list[str]):
    total = 0
    num_turn_on = 12
    
    for line in data:
        turned_on_indicies = []
        
        for i in range(num_turn_on):
            largest = -1
            largest_index = -1
    
            start_index = turned_on_indicies[i-1] if i > 0 else -1
            for li in range(start_index+1, len(line)-(num_turn_on-i-1)):
                val = int(line[li])
                
                if val > largest:
                    largest = val
                    largest_index = li
                    
            turned_on_indicies.append(largest_index)
               
        num_str = "".join(map(lambda idx: line[idx], turned_on_indicies))
                
        val = int(num_str)
        total += val
    
    print(f"Total: {total}")
