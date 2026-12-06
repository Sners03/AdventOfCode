from typing import Callable

movement_pattern = "roygbv"

def read_input(file_name: str) -> str:
    with open(file_name, "r") as file:
        return file.read()

get_instruction_index: Callable[[str], int] = lambda position: movement_pattern.index(position)

def apply_instructions(instructions: str) -> int:
    current_position = "r"
    full_distance = 0

    for character in instructions:
        distance = (get_instruction_index(character) - get_instruction_index(current_position)) % 6
        full_distance += distance if distance > 0 else 6
        current_position = character

    return full_distance

if __name__ == "__main__":
    input_data = read_input("input.txt")
    #input_data = "vbgyor"
    full_distance = apply_instructions(input_data)
    print(full_distance)

