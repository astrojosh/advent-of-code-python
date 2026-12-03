"""Module for testing the solution to the year 2024 problem set on day 3."""

from .solution_tester import SolutionTester


class TestYear2024Day03(SolutionTester):
    """Class for testing the solution to the year 2024 problem set on day 3."""

    @property
    def year(self) -> str:
        return "2024"

    @property
    def day(self) -> str:
        return "day_03"

    def test_example_part_1(self) -> None:
        assert self.example_part_1_output == 161

    def test_part_1(self) -> None:
        assert self.part_1_output == 169021493

    def test_example_part_2(self) -> None:
        assert self.example_part_2_output == 48

    def test_part_2(self) -> None:
        assert self.part_2_output == 111762583


if __name__ == "__main__":
    TestYear2024Day03.display_outputs()
