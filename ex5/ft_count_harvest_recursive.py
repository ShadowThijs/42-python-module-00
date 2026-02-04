"""Recursive harvest counter.

An recursive way to count up the days until harvest is needed
"""


def recursion(days: int, current_day: int):
    """Recursion helper."""
    if (current_day == days):
        print(f"Day {current_day}")
    else:
        print(f"Day {current_day}")
        recursion(days, current_day + 1)


def ft_count_harvest_recursive():
    """Count harvest recursive.

    Count up the days until harvest
    """
    days: int = int(input("Days until harvest: "))
    current_day: int = 1
    recursion(days, current_day)
    print("Harvest time!")
