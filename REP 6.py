# TASK 1

'''names = ["Richard", "Igor", "Jonathan", "Alice", "Mary", "Bonnie"]

for i in names:
    print(f"Hello, {i}!")'''

# TASK 2

'''phrase = "I'm learning loops"

for i in range(10):
    print(phrase)'''

# TASK 3 

'''stations = ["Малиновка", "Рябиновка", "Суслово", "Дрожжино", "Звягино"]

for i in stations:
    if i == stations[4]: print(f"Final train station: {i}")
    else:
        print(f"Current train station: {i}")'''
        
# TASK 4

'''shop = ["Laptop", "Smartphone", "Watch", "Tablet", "Headphones"]

for i in shop:
    if i == shop[0]: print("I'm buying this...")
    else:
        print(f"{i} - i don't need it")'''

# TASK 5
'''import re

tasks = [
    "Сдать проект (Важная)",
    "Сходить в магазин",
    "Позвонить врачу (Важная)",
    "Убраться в комнате",
    "Подготовить отчёт"
]

for i, value in enumerate(tasks, start=1):
    prefix = "!" if re.search(r"\(Важная\)", value) else ""
    print(f"{prefix}{i}: {value}")'''

# TASK 6

'''amount = int(input("How much numbers do u wanna input? : "))
numbers = []

for i in range(amount):
    v = int(input("Input your numbers : "))
    numbers.append(str(v))

print(numbers)'''

# TASK 7

'''a = 0

while a < 10:
    a += 1
    print(f"Loop worked {a} times")'''

# TASK 8

'''while True:
    key = input("Enter input key:").lower()

    if key == "a":
        print("Character moved left")
    elif key == "d":
        print("Character moved right")
    elif key == "s":
        print("Character moved back")
    elif key == "w":
        print("Character moved front")
    elif key == "stop":
        print("Movement stopped")
        break
    else:
        print("Wrong control key.Try again")
        continue'''

# TASK 9

'''while True:
    a = int(input("Please input a number from 1 to 9"))
    if a < 1 or a > 9: continue

    for i in range(11):
        print(f"{a} * {i} = {a * i}")
    break'''

# TASK 10

'''tries = 3

puzzles = [
    "У меня есть ключ, но нет дверей. Что я?",
    "Что растет, но не живое?",
    "Я всегда впереди, но никогда не могу идти. Что я?",
    "Что можно взять в руки, но нельзя убить?",
    "Чем больше берешь, тем больше оставляешь. Что это?"
]

answers = [
    "Пиано",
    "Стенограмма",
    "Будущее",
    "Кубик льда",
    "Следы"
]


while tries > 0:
    print(f"Tries left : {tries}")

    for i, puzzle in enumerate(puzzles): 
        print(puzzle)
        answer = input("Your answer : ")
        if answer == answers[i]:
            print('Correct')
        else:
            print('Incorrect, try again')

    tries -= 1 
    if tries == 0: break'''

# LOOPS TEST

import random
import time
import math

day_count = 1
bonus_multiplier = 1
bonus_Coins = 0

while True:
    fund = int(input("Enter starting fund ( not less than 10 ): "))
    if fund >= 10:
        print("Accepted!")
    else:
        print("Too small fund, try again")
        continue

    days = int(input("Enter days for growth ( from 3 to 10 ): "))
    if 3 <= days <= 10:
        print(f"Accepted! The tree will grow for {days} days" )
        break
    else:
        print("Too small or too high amount of days. Try again")
        continue

for i in range(days):
    daily_multiplier = random.randint(1 , 5) + bonus_multiplier

    print(f"-- Current day: {day_count} in {days} --")
    print(f"Current fund: {math.ceil(fund)}")
    print(f"Current Daily multiplier: {daily_multiplier}")
    interactions = {
        "1": "1. Water the tree (costs 1)",
        "2": "2. Do nothing (costs 0)",
        "3": "3. Fertilize the tree (costs 2)",
        "4": "4. Bonus coins balance"
    }

    for i, interaction  in interactions.items():
        while True:
            for opt in interactions.values():
                print(opt)

            interaction_selected = int(input("Enter option number (1 - 3): "))
            if 1 <= interaction_selected <= 3:
                break

        if interaction_selected == 1:
            fund -= 1
            print(f"Watered the tree. Current fund: {fund}")
            bonus_multiplier += 0.2
            break
        elif interaction_selected == 2:
            print(f"You did nothing. Current fund: {fund}")
            break
        elif interaction_selected == 3:
            fund -= 2
            print(f"You fertilized the tree. Current fund: {fund}")
            bonus_multiplier += 0.5
            break
        elif interaction_selected == 4:
            print(f"Your bonus coins: {bonus_Coins}")

    print("Do you want to trade your fund for bonus coins? (yes or no)")
    answer = input()
    
    

    day_count += 1
    fund *= daily_multiplier
    
    time.sleep(3)
