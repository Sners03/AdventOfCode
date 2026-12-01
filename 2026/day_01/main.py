from typing import Callable

def read_input(file_name: str) -> list[int]:
    with open(file_name, "r") as file:
        return list(
            map(
                int,
                file.read().splitlines()
            )
        )

count_ids: Callable[[int, list[int]], tuple[int,int]] = lambda container_id, ids: (container_id, ids.count(container_id))

def part_1(ids:list[int]) -> int:
    distinct_ids = set(ids)
    counted_ids = sorted(
        map(
            lambda id: count_ids(id,ids),
            distinct_ids),
        key=lambda x: x[1],
        reverse=True)
    return (counted_ids[0][0]
            * counted_ids[1][0]
            * counted_ids[2][0])

if __name__ == "__main__":
    ids = read_input("part_1_input.txt")
    solution = part_1(ids)
    print(solution)
