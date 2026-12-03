"""Module for testing the solution to the year 2026 problem set on day 1."""

from .solution_tester import SolutionTester


class TestYear2026Day01(SolutionTester):
    """Class for testing the solution to the year 2026 problem set on day 1."""

    @property
    def year(self) -> str:
        return "2026"

    @property
    def day(self) -> str:
        return "day_01"

    def test_example_part_1(self) -> None:
        assert self.example_part_1_output == 186276

    def test_part_1(self) -> None:
        assert self.part_1_output == 689672100

    def test_example_part_2(self) -> None:
        assert self.example_part_2_output == 193050

    def test_part_2(self) -> None:
        assert self.part_2_output == 157068288


if __name__ == "__main__":
    TestYear2026Day01.display_outputs()
