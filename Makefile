NAME        = mazegen
CONFIG      = config.txt
MYPY_FLAGS  =  --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs
RUN_CMD     = -m mazegen.a_maze_ing

install:
	pip install -e .
	@echo "Setup complete!"

run:
	python3 $(RUN_CMD) $(CONFIG) || true

debug:
	python3 -m pdb $(RUN_CMD) $(CONFIG)

lint:
	python3 -m flake8 .
	python3 -m mypy $(MYPY_FLAGS) .

clean:
	@echo "Cleaning cache files..."
	rm -rf dist
	rm -rf __pycache__
	rm -rf mazegen/__pycache__
	rm -rf .mypy_cache
	rm -rf *.egg-info
	rm -rf build
	rm output_maze.txt

.PHONY: install run debug lint clean