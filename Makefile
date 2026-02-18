# Variables
NAME        = mazegen
VENV        = .venv
PYTHON      = python3
PIP         = $(VENV)/bin/pip
PY_VENV     = $(VENV)/bin/python3
CONFIG      = config.txt

RUN_CMD     = -m mazegen.a_maze_ing

# Rules

all: install run

install:
	@echo "Installing virtualenv locally..."
	pip3 install --user virtualenv
	@echo "Creating virtual environment..."
	python3 -m virtualenv $(VENV)
	@echo "Installing dependencies..."
	$(PIP) install --upgrade pip
	$(PIP) install -r requirements.txt
	@echo "Installing the project in editable mode..."
	$(PIP) install -e .
	@echo "Setup complete!"

run:
	@echo "Running $(NAME)..."
	$(PY_VENV) $(RUN_CMD) $(CONFIG) || true

package:
	@echo "Building distribution package..."
	$(PYTHON) setup.py sdist bdist_wheel

debug:
	$(PY_VENV) -m pdb -m mazegen.a_maze_ing $(CONFIG)

lint:
	@echo "Running flake8 & mypy..."
	$(PY_VENV) -m flake8 .
	$(PY_VENV) -m mypy --ignore-missing-imports .

clean:
	@echo "Cleaning cache files..."
	rm -rf __pycache__
	rm -rf mazegen/__pycache__
	rm -rf .mypy_cache
	rm -rf *.egg-info
	rm -rf build
	rm -f *.pyc

fclean: clean
	@echo "Full cleanup (removing venv & dist)..."
	rm -rf $(VENV)
	rm -rf dist
	rm output_maze.txt

re: fclean all

.PHONY: all install run package debug lint clean fclean re