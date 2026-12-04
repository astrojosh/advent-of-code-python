"""Module for implementing the solution to the problem set on day 2."""


def part_1_answer(input_data: str) -> int:
    reports = [[int(y) for y in x.split(" ")] for x in input_data.splitlines()]
    diffs = [set(b - a for a, b in zip(report, report[1:])) for report in reports]
    allowed_sets = [
        {1},
        {1, 2},
        {1, 3},
        {1, 2, 3},
        {2},
        {2, 3},
        {3},
        {-1},
        {-1, -2},
        {-1, -3},
        {-1, -2, -3},
        {-2},
        {-2, -3},
        {-3},
    ]
    return len([x for x in diffs if x in allowed_sets])


def part_2_answer(input_data: str) -> int:
    reports = [[int(y) for y in x.split(" ")] for x in input_data.splitlines()]
    diffs = [
        [
            set(
                b - a
                for a, b in zip(
                    report[:i] + report[i + 1 :], (report[:i] + report[i + 1 :])[1:]
                )
            )
            for i in range(len(report))
        ]
        for report in reports
    ]
    allowed_sets = [
        {1},
        {1, 2},
        {1, 3},
        {1, 2, 3},
        {2},
        {2, 3},
        {3},
        {-1},
        {-1, -2},
        {-1, -3},
        {-1, -2, -3},
        {-2},
        {-2, -3},
        {-3},
    ]
    return sum(any(1 for y in x if y in allowed_sets) for x in diffs)
