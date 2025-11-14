import matplotlib.patches as mpatches
from random import choice

# Defining this function only to increase code readability
# and avoiding magic numbers (at least without context) during
# the creation of new axes.

# Note to myself:
# left_percentage = % of left margin from the figure
# bottom_percentage = % of bottom margin from the figure

def rect_proportions(left_percentage, bottom_percentage, width, height):
    return (left_percentage, bottom_percentage, width, height)

def not_change(doors, correct_door) -> tuple[bool, int]:
    current_choice = choice(doors)
    return (correct_door == current_choice, current_choice)

def change(doors, correct_door) -> tuple[bool, int]:
    current_choice = choice(doors)
    doors = [d for d in doors if d != current_choice and d != correct_door]

    return (True, correct_door) if len(doors) != 2 else (False, choice(doors))

# Also defining this for better code readability + simplification

def create_rect(coords: tuple[float, float], width, height):
    return mpatches.Rectangle(coords, width, height)