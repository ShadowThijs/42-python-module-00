"""Water reminder.

Check if plants need watering
"""


def ft_water_reminder():
    """Water reminder.

    Check if plants need watering
    Enter days since watering to determine if plants need water
    """
    watered: int = int(input("Days since last watering: "))
    needs_water: int = 2
    if (watered > needs_water):
        print("Water the plants!")
    else:
        print("Plants are fine")
