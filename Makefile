# Variables
NAME        = mazegen
VENV        = .venv
PYTHON      = python3
PIP         = $(VENV)/bin/pip
PY_VENV     = $(VENV)/bin/python3
CONFIG      = config.txt
MYPY_FLAGS  =  --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

RUN_CMD     = -m mazegen.a_maze_ing

# Rules

all: install run

install:
	pip install virtualenv
	python3 -m virtualenv $(VENV)
	$(PIP) install -r requirements.txt
	$(PIP) install -e .
	@echo "Setup complete!"

run:
	$(PY_VENV) $(RUN_CMD) $(CONFIG) || true

package:
	$(PYTHON) setup.py sdist bdist_wheel
	cp dist/mazegen-*.whl .
	cp dist/mazegen-*.tar.gz .

debug:
	$(PY_VENV) -m pdb -m mazegen.a_maze_ing $(CONFIG)

lint:
	$(PY_VENV) -m flake8 .
	$(PY_VENV) -m mypy $(MYPY_FLAGS) .

clean:
	@echo "Cleaning cache files..."
	rm -rf __pycache__
	rm -rf mazegen/__pycache__
	rm -rf .mypy_cache
	rm -rf *.egg-info
	rm -rf build
	rm -f *.pyc

fclean: clean
	@echo "Full cleanup (removing venv & dist & other files)..."
	rm -rf $(VENV)
	rm -rf dist
	rm output_maze.txt

re: fclean all

.PHONY: all install run package debug lint clean fclean re