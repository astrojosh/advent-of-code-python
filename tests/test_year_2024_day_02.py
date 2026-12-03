"""Module for testing the solution to the year 2024 problem set on day 2."""

from .solution_tester import SolutionTester


class TestYear2024Day02(SolutionTester):
    """Class for testing the solution to the year 2024 problem set on day 2."""

    @property
    def year(self) -> str:
        return "2024"

    @property
    def day(self) -> str:
        return "day_02"

    def test_example_part_1(self) -> None:
        assert self.example_part_1_output == 2

    def test_part_1(self) -> None:
        assert self.part_1_output == 559

    def test_example_part_2(self) -> None:
        assert self.example_part_2_output == 4

    def test_part_2(self) -> None:
        assert self.part_2_output == 601


if __name__ == "__main__":
    TestYear2024Day02.display_outputs()
