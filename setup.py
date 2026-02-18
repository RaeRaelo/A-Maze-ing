from setuptools import setup, find_packages

setup(
    name="mazegen",
    version="1.0.0",
    description="A Maze Generator and Solver Project for 42",
    author="aryahi, adahadda", 
    packages=find_packages(),
    install_requires=[
        "flake8",
        "mypy",
        "Pillow"
    ],
    python_requires=">=3.10",
)
