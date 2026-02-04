"""Iterative harvest counter.

An iterative way to count up the days until harvest is needed
"""


def ft_count_harvest_iterative():
    """Count harvest iterative.

    Count up the days until harvest
    """
    days: int = int(input("Days until harvest: "))
    current_day: int = 1
    while (current_day <= days):
        print(f"Day {current_day}")
        current_day += 1
    print("Harvest time!")
