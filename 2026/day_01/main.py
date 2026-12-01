from typing import Callable


def read_input(file_name: str) -> list[int]:
    with open(file_name, "r") as file:
        return list(
            map(
                int,
                file.read().splitlines()
            )
        )


count_id: Callable[[int, list[int]], tuple[int, int]] = lambda container_id, ids: (container_id,
                                                                                    ids.count(container_id))

multiply_ids: Callable[[list[tuple[int, int]]], int] = lambda counted_ids: (
            counted_ids[0][0] * counted_ids[1][0] * counted_ids[2][0])

def count_ids(ids: list[int], reverse: bool) -> list[tuple[int, int]]:
    distinct_ids = set(ids)
    return sorted(
        map(
            lambda id: count_id(id, ids),
            distinct_ids),
        key=lambda x: x[1],
        reverse=reverse
    )

def part_1(ids: list[int]) -> int:
    counted_ids = count_ids(ids, reverse=True)
    return multiply_ids(counted_ids)


def part_2(ids: list[int]) -> int:
    counted_ids = count_ids(ids, reverse=False)
    return multiply_ids(counted_ids)


if __name__ == "__main__":
    ids = read_input("input.txt")
    solution_1 = part_1(ids)
    solution_2 = part_2(ids)
    print(f"solution 1: {solution_1}")
    print(f"solution 2: {solution_2}")
