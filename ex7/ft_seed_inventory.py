"""Seed tracker.

Track, manage seed packets and displaying information
"""


def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    """Seed inventory tracker."""
    type_1: str = "packets"
    type_2: str = "grams"
    type_3: str = "area"
    if (unit == type_1):
        print(f"{seed_type.capitalize()} seeds: {quantity} {unit} available")
    elif (unit == type_2):
        print(f"{seed_type.capitalize()} seeds: {quantity} {unit} total")
    elif (unit == type_3):
        part1: str = f"{seed_type.capitalize()} seeds: "
        part2: str = f"covers {quantity} square meters"
        print(part1 + part2)
    else:
        print("Unknown unit type")
