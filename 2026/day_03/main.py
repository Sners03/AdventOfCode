import sys

test_input_1 = [
    "#...#",
    ".....",
    ".....",
    ".....",
    "#...#",
]

test_input_2 = [
    "#.###",
    ".##.#",
    "##.##",
    ".#.#.",
    ".##.#"
]

test_input_3 = [
    "#.#.#",
    ".....",
    "#.#.#",
    ".....",
    "#.#.#"
]

test_input_4 = [
    "#####",
    "#####",
    "#####",
    "#####",
    "#####"
]

def read_input(file_name: str) -> list[str]:
    with open(file_name, "r") as file:
        return file.read().splitlines()


def get_distance_to_border(forest_map_size, x, y):
    distance_to_border_bottom = forest_map_size - y
    distance_to_border_right = forest_map_size - x
    return distance_to_border_bottom if distance_to_border_bottom < distance_to_border_right else distance_to_border_right


# first idea sadly O(n^3) solution
def count_squares(forest_map: list[str]) -> int:
    forrest_count = 0
    forest_map_size = len(forest_map)  # luckily all maps in test are squares
    for y, row in enumerate(forest_map):
        for x, square in enumerate(row):
            if square == "#":
                distance_to_border = get_distance_to_border(forest_map_size, x, y)
                for square_size in range(1, distance_to_border):
                    if (forest_map[y + square_size][x] == "#"
                            and forest_map[y][x + square_size] == "#"
                            and forest_map[y + square_size][x + square_size] == "#"):
                        forrest_count += 1
                        #print(f"found square of size {square_size} at {x}, {y}, total squares: {forrest_count}")

    return forrest_count

def run_tests():
    print(f"total squares test_1: {count_squares(test_input_1)}, expected 1")
    print(f"total squares test_2: {count_squares(test_input_2)}, expected 1")
    print(f"total squares test_3: {count_squares(test_input_3)}, expected 5")
    print(f"total squares test_4: {count_squares(test_input_4)}, expected 30")


if __name__ == "__main__":
    forest_map = read_input("input.txt")
    #run_tests()
    print(f"total squares: {count_squares(forest_map)}")
