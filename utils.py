from random import choice
from numpy import array, delete, setdiff1d

def not_change(doors, correct_door):
    current_choice = choice(doors)
    return correct_door == current_choice
        

def change(doors, correct_door):
    current_choice = choice(doors)
    doors = setdiff1d(doors, array(current_choice))

    if doors[0] != correct_door:
        doors = delete(doors, 0)
    else:
        doors = delete(doors, 1)
    
    current_choice = doors[0]

    return current_choice == correct_door