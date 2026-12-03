"""Module for testing the solution to the year 2023 problem set on day 7."""

from .solution_tester import SolutionTester


class TestYear2023Day07(SolutionTester):
    """Class for testing the solution to the year 2023 problem set on day 7."""

    @property
    def year(self) -> self:
        return "2023"

    @property
    def day(self) -> str:
        return "day_07"

    def test_example_part_1(self) -> None:
        assert self.example_part_1_output == 6440

    def test_part_1(self) -> None:
        assert self.part_1_output == 247815719

    def test_example_part_2(self) -> None:
        assert self.example_part_2_output == 5905

    def test_part_2(self) -> None:
        assert self.part_2_output == 248747492


if __name__ == "__main__":
    TestYear2023Day07.display_outputs()
