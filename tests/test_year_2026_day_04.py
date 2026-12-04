"""Module for testing the solution to the year 2026 problem set on day 4."""

from .solution_tester import SolutionTester


class TestYear2026Day04(SolutionTester):
    """Class for testing the solution to the year 2026 problem set on day 4."""

    @property
    def year(self) -> str:
        return "2026"

    @property
    def day(self) -> str:
        return "day_04"

    def test_example_part_1(self) -> None:
        assert self.example_part_1_output == 16

    def test_part_1(self) -> None:
        assert self.part_1_output == 8066

    def test_example_part_2(self) -> None:
        assert self.example_part_2_output == 16

    def test_part_2(self) -> None:
        assert self.part_2_output == 1959


if __name__ == "__main__":
    TestYear2026Day04.display_outputs()
