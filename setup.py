from setuptools import setup

setup(
    name="mazegen",
    version="1.0.0",
    description="A Maze Generator and Solver Project for 42",
    author="aryahi, adahadda",
    packages=["mazegen"],
    install_requires=[
        "flake8",
        "mypy"
    ],
    python_requires=">=3.10",
)
