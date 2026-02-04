"""Plant harvest age check.

All functions for checking if a plant can be harvested based on age
"""


def ft_plant_age():
    """Plant age checker.

    Check if a plant can be harvested (needs to be older than 60 days)
    """
    age: int = int(input("Enter plant age in days: "))
    harvest: int = 60
    if (age > harvest):
        print("Plant is ready to harvest!")
    else:
        print("Plant needs more time to grow.")
