"""Module for testing the solution to the year 2026 problem set on day 8."""

from .solution_tester import SolutionTester


class TestYear2026Day08(SolutionTester):
    """Class for testing the solution to the year 2026 problem set on day 8."""

    @property
    def year(self) -> str:
        return "2026"

    @property
    def day(self) -> str:
        return "day_08"

    def test_example_part_1(self) -> None:
        assert self.example_part_1_output == "dceacbed"

    def test_part_1(self) -> None:
        assert self.part_1_output == "vhmwnmfnvhmfctvh"

    def test_example_part_2(self) -> None:
        assert self.example_part_2_output == "edebcaac"

    def test_part_2(self) -> None:
        assert self.part_2_output == "mwnctmhmwnctvhfm"


if __name__ == "__main__":
    TestYear2026Day08.display_outputs()
