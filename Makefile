# Build the installed skills from their sources, and run the checks CI runs.
.PHONY: build test

build:
	python3 scripts/build-skills.py

test:
	scripts/check-skills.sh
	python3 -B -m unittest discover -s scripts -p 'test_*.py'
