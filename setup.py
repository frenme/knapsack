from setuptools import find_packages, setup

setup(
    name="knapsack",
    version="0.1.0",
    description="Knapsack solvers",
    packages=find_packages(exclude=["tests"]),
)
