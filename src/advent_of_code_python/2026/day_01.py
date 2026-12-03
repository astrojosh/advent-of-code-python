"""Module for implementing the solution to the problem set on day 1."""


def order_ids(input_data: str) -> list[int]:
    container_ids = [int(container_id) for container_id in input_data.splitlines()]
    sorted_ids = sorted(
        container_ids,
        key=lambda container_id: sum(
            container_id == _container_id for _container_id in container_ids
        ),
    )
    seen = []
    for container_id in sorted_ids:
        seen += [container_id] if container_id not in seen else []
    return seen


def part_1_answer(input_data: str) -> int:
    a, b, c = order_ids(input_data)[-3:]
    return a * b * c


def part_2_answer(input_data: str) -> int:
    a, b, c = order_ids(input_data)[:3]
    return a * b * c
