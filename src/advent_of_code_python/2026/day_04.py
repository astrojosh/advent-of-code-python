"""Module for implementing the solution to the problem set on day 4."""

from itertools import zip_longest


def minimal_barcode_length(barcode: str) -> int:
    num_instructions = len(barcode)
    for length in range(1, num_instructions):
        batched_barcode = (
            barcode[batch_num * length : (batch_num + 1) * length]
            for batch_num in range((num_instructions // length) + 1)
        )
        if all(
            len(set(position) - {None, "?"}) <= 1
            for position in zip_longest(*batched_barcode)
        ):
            return length
    return num_instructions


def part_1_answer(input_data: str) -> int:
    return sum(minimal_barcode_length(barcode) for barcode in input_data.splitlines())


def part_2_answer(input_data: str) -> int:
    return minimal_barcode_length(input_data.replace("\n", ""))
