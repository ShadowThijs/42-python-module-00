"""Summarizer.

A summarizer for garden information such as name and amount of plants
"""


def ft_garden_summary():
    """Garden summarizer.

    Summarize input of garden information
    """
    garden_name: str = input("Enter garden name: ")
    plants: str = input("Enter number of plants: ")
    print(f"Garden: {garden_name}")
    print(f"Plants: {plants}")
    print("Status: Growing well!")
