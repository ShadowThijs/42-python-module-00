import sys
import os

def test_ft_exercise(exercise_file_name, exercise_number):
    """
    This function tries to run one of your exercises from ex{number} folders.

    For example: test_ft_exercise("ft_plot_area", 1) will:
    - Look for a file called ft_plot_area.py in ex1/
    - Import it
    - Call the function ft_plot_area() inside it
    """
    print(f"\n=== Testing {exercise_file_name} (ex{exercise_number}) ===")

    try:
        # Add the exercise folder to the path
        exercise_path = f"ex{exercise_number}"
        if exercise_path not in sys.path:
            sys.path.insert(0, exercise_path)

        # Import your exercise file
        ft_module = __import__(exercise_file_name)

        # Remove the path after importing to avoid conflicts
        if exercise_path in sys.path:
            sys.path.remove(exercise_path)

        # Get the function from your file
        ft_function = getattr(ft_module, exercise_file_name)

        # Special handling for ft_seed_inventory (Exercise 7)
        if exercise_file_name == "ft_seed_inventory":
            print("Testing with different seed types and units:\n")
            ft_function("tomato", 15, "packets")
            ft_function("carrot", 8, "grams")
            ft_function("lettuce", 12, "area")
            print("\nTesting with unknown unit:")
            ft_function("basil", 5, "unknown")
        else:
            ft_function()

    except ImportError:
        print(f"❌ Could not find {exercise_file_name}.py in ex{exercise_number}/")
        print(f"   Make sure your file exists in the ex{exercise_number} folder")

    except AttributeError:
        print(f"❌ Could not find function {exercise_file_name}() in your file")
        print(f"   Make sure you have: def {exercise_file_name}():")

    except TypeError as error:
        msg = str(error)
        if "missing" in msg and "required positional argument" in msg:
            print(f"❌ Function signature error: {error}")
            print("   For exercise 7, make sure your function takes parameters:")
            print(f"   def {exercise_file_name}(seed_type: str, quantity: int, unit: str) -> None:")
        else:
            print(f"❌ Type error: {error}")
            print("   Check your function parameters and types")

    except Exception as error:
        print(f"❌ Error running your function: {error}")
        print("   Check your code for syntax errors")


def main():
    """Run main function - this runs when you execute: python3 main.py ."""
    print("🌱 Welcome to Growing Code! 🌱")
    print("This helper will test your exercises for you.")
    print("\nWhich exercise would you like to test?")
    print()
    print("0 - ft_hello_garden     (Say hello to the garden community)")
    print("1 - ft_plot_area        (Calculate garden plot area)")
    print("2 - ft_harvest_total    (Add up harvest weights)")
    print("3 - ft_plant_age        (Check if plant is ready)")
    print("4 - ft_water_reminder   (Check if plants need water)")
    print("5 - ft_count_harvest    (Count days to harvest)")
    print("6 - ft_garden_summary   (Display garden info)")
    print("7 - ft_seed_inventory    (Seed inventory with type hints)")
    print("a - test all exercises")
    print()

    choice = input("Enter your choice: ")

    # Test the exercise based on user choice
    if choice == "0":
        test_ft_exercise("ft_hello_garden", 0)
    elif choice == "1":
        test_ft_exercise("ft_plot_area", 1)
    elif choice == "2":
        test_ft_exercise("ft_harvest_total", 2)
    elif choice == "3":
        test_ft_exercise("ft_plant_age", 3)
    elif choice == "4":
        test_ft_exercise("ft_water_reminder", 4)
    elif choice == "5":
        test_ft_exercise("ft_count_harvest_iterative", 5)
        test_ft_exercise("ft_count_harvest_recursive", 5)
    elif choice == "6":
        test_ft_exercise("ft_garden_summary", 6)
    elif choice == "7":
        test_ft_exercise("ft_seed_inventory", 7)
    elif choice == "a":
        # Test all exercises one by one
        test_ft_exercise("ft_hello_garden", 0)
        test_ft_exercise("ft_plot_area", 1)
        test_ft_exercise("ft_harvest_total", 2)
        test_ft_exercise("ft_plant_age", 3)
        test_ft_exercise("ft_water_reminder", 4)
        test_ft_exercise("ft_count_harvest_iterative", 5)
        test_ft_exercise("ft_count_harvest_recursive", 5)
        test_ft_exercise("ft_garden_summary", 6)
        test_ft_exercise("ft_seed_inventory", 7)
    else:
        print("❌ Invalid choice! Please enter 0, 1, 2, 3, 4, 5, 6, 7, or a")


if __name__ == "__main__":
    main()
