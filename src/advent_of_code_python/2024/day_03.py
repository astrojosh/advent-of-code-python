"""Module for implementing the solution to the problem set on day 3."""

import re


def part_1_answer(input_data: str) -> int:
    return sum(
        int(a) * int(b) for a, b in re.findall(r"mul\((\d+),(\d+)\)", input_data)
    )


def part_2_answer(input_data: str) -> int:
    temp = re.findall(r"(do\(\)|don\'t\(\))|mul\((\d+),(\d+)\)", input_data)
    y = [True]
    for a, b, c in temp:
        y.append(int(b) * int(c) * int(bool(y[-1])) if a == "" else a == "do()")
    return sum(x for x in y if not isinstance(x, bool))
