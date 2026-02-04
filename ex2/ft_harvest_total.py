"""Harvest Total.

Function to count up all the harvest from 3 days
"""


def ft_harvest_total():
    """Harvest total.

    Count up harvest across 3 days
    """
    day_1: int = int(input("Day 1 harvest: "))
    day_2: int = int(input("Day 2 harvest: "))
    day_3: int = int(input("Day 3 harvest: "))
    print(f"Total harvest: {day_1 + day_2 + day_3}")
