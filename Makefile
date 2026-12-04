.PHONY: run test

run:
	@python -m tests.test_year_$(year)_day_$(day)

test:
	@pytest tests/test_year_$(year)_day_$(day).py -k "$(part)"
