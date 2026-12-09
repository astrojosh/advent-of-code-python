"""Module for implementing the solution to the problem set on day 8."""

import math


class Password:
    def __init__(self, input_data: str, offset: int = 0) -> None:
        seed, start, length = [line.split(" ")[-1] for line in input_data.splitlines()]
        self.seed = seed
        self.start = int(start) + offset
        self.length = int(length)

    def calculate_num_steps(self, start: int) -> int:
        additional_letters_neeeded = start + self.length - len(self.seed)
        return math.ceil(-0.5 + math.sqrt(1 + 8 * additional_letters_neeeded) / 2)

    def calculate_reduced_start(self, start: int) -> int:
        num_steps = self.calculate_num_steps(start)
        size_at_biggest_step = (num_steps**2 + num_steps) // 2 + len(self.seed)
        reduced_start = num_steps + (size_at_biggest_step - start - self.length) + 1
        if reduced_start < 2 * (size_at_biggest_step - start) + 1:
            return start
        return reduced_start

    def reduce_start_position(self, start: int) -> tuple[int, int]:
        direction = 1
        while start > (reduced_start := self.calculate_reduced_start(start)):
            start = reduced_start
            direction *= -1
        return start, direction

    def calculate(self) -> str:
        start, direction = self.reduce_start_position(self.start)
        num_steps = self.calculate_num_steps(start)
        for i in range(num_steps):
            self.seed += self.seed[i : 2 * i + 1][::-1]
        return self.seed[start - 1 : start + self.length - 1][::direction]


def part_1_answer(input_data: str) -> str:
    return Password(input_data).calculate()


def part_2_answer(input_data: str) -> str:
    return Password(input_data, offset=100000000000000).calculate()
