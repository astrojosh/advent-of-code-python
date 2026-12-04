"""Module for implementing the solution to the problem set on day 1."""


def part_1_answer(input_data: str) -> int:
    numbers = [
        [int(number) for number in line.split("   ")]
        for line in input_data.splitlines()
    ]
    lists = sum(abs(x - y) for x, y in zip(*[sorted(l) for l in zip(*numbers)]))
    return lists


def part_2_answer(input_data: str) -> int:
    numbers = [
        [int(number) for number in line.split("   ")]
        for line in input_data.splitlines()
    ]
    list1, list2 = list(zip(*numbers))
    return sum(x * len([y for y in list2 if y == x]) for x in list1)
