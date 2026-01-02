"""Plot an Area.

Program designed to ask for plot information to plot it.
"""

def ft_plot_area():
    """Plot area.

    Plot an area based on length and width
    """
    length: int = int(input("Enter length: "))
    width: int = int(input("Enter width: "))
    print(f"Plot area: {length * width}")

