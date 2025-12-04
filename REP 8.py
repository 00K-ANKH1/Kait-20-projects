# TASK 1

'''from math import *

number_square = 16
number_sin = 30
number_fac = 3

def math_operations(operation, value):
    
    result = operation(value)
    return result


number_square = math_operations(sqrt, number_square)
number_sin = math_operations(sin, number_sin)
number_fac = math_operations(factorial, number_fac)
print(number_square, number_sin, number_fac)'''

# TASK 2

'''import random

for i in range(1, 6):
    number_random = random.randint(1, 5) 
    print(number_random)'''

# TASK 3

'''from datetime import *

deltatime = timedelta(days=7)
print(datetime.now())
print(date.today())
print(date.today() + deltatime)'''

# TASK 4

'''import random
import colorama

colorama.init(autoreset=True)

random_number = random.randint(0, 10)
wrong_tries = 0

input_number = int(input("Enter your number: "))

while True:
    if input_number == random_number:
        print(colorama.Fore.GREEN + "Guessed correctly!")
        print(f"Wrong tries: {wrong_tries}")
        break
    elif input_number < random_number:
        print(colorama.Fore.RED + "Incorrect number. Your number is smaller")
        input_number = int(input("Enter your number: "))
        wrong_tries += 1
    elif input_number > random_number:
        print(colorama.Fore.RED + "Incorrect number. Your number is bigger")
        input_number = int(input("Enter your number: "))
        wrong_tries += 1'''

# TASK 5

'''import random
import time
import colorama

colorama.init(autoreset=True)

DICE_ART = {
    1: (
        "┌─────────┐",
        "│         │",
        "│    ●    │",
        "│         │",
        "└─────────┘"
    ),
    2: (
        "┌─────────┐",
        "│  ●      │",
        "│         │",
        "│      ●  │",
        "└─────────┘"
    ),
    3: (
        "┌─────────┐",
        "│  ●      │",
        "│    ●    │",
        "│      ●  │",
        "└─────────┘"
    ),
    4: (
        "┌─────────┐",
        "│  ●   ●  │",
        "│         │",
        "│  ●   ●  │",
        "└─────────┘"
    ),
    5: (
        "┌─────────┐",
        "│  ●   ●  │",
        "│    ●    │",
        "│  ●   ●  │",
        "└─────────┘"
    ),
    6: (
        "┌─────────┐",
        "│  ●   ●  │",
        "│  ●   ●  │",
        "│  ●   ●  │",
        "└─────────┘"
    )
}

def roll_dice() -> int:
    return random.randint(1, 6)

def display_dice(value) -> str:
    if value in DICE_ART:
        for line in DICE_ART[value]:
            print(line)

def play_game():
# main game func
    print("Welcome to the dice game!")
    print("The computer rolls first")
    time.sleep(1)

    while True:
        # Computer turn
        print("\n--- Computer turn ---")
        input("Press Enter for computer to roll dice...")
        comp_roll: int = roll_dice()
        display_dice(comp_roll)
        print(f"Computer rolled: {comp_roll}")
        time.sleep(1)

        # User turn
        print("\n--- Your turn ---")
        input("Press Enter to roll dice...")
        user_roll: int = roll_dice()
        display_dice(user_roll)
        print(f"You rolled: {user_roll}")
        time.sleep(1)

        # Define winner
        print("\n--- Round result ---")
        if user_roll > comp_roll:
            print(colorama.Fore.GREEN + "You won!")
            break
        elif comp_roll > user_roll:
            print(colorama.Fore.RED + "Computer won. Better luck next time!")
            break
        else:
            print(colorama.Fore.YELLOW + "Draw! Rolling again...")
            time.sleep(2)

if __name__ == "__main__":
    play_game()'''
