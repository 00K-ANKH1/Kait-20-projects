# TASK 1

'''age = int(input())

if age < 18:
    print("you're not an adult")
elif age >= 18 and age <= 65:
    print("you're an able-bodied person")
elif age > 65:
    print("you're a pensioner")'''

# TASK 2

'''totalPrice = int(input())

if totalPrice < 1000:
    print("no discount")
elif totalPrice >= 1000 and totalPrice < 5000:
    print("5% discount")
elif totalPrice >= 5000:
    print("10% discount")'''

# TASK 3

'''num1 = int(input("Enter first number"))
num2 = int(input("Enter second number"))

operation = input("Enter the operation (+, -, *, /)")

if operation == "+":
    print(num1 + num2)
elif operation == "-":
    print(num1 - num2)
elif operation == "*":
    print(num1 * num2)
elif operation == "/":
    print(num1 / num2)
    if num2 != 0:
        print(num1 / num2)
    else:
        print("Error: Division by zero is not allowed.")
else:
    print("wrong operation")'''

# TASK 4

'''number = int(input())

if number % 2 == 0 and number % 10 == 2 or number % 10 == 6:
    print("True")
else:
    print("False")'''

# TASK 5

'''password = "qwerty123"
newPassword = input("Enter your password:")

if newPassword == password:
    print("Доступ разрешён")
elif newPassword != password:
    print("Неверный пароль")'''

# TASK 6 

'''parrots_map = {
    "B1": "blue", "B2": "green", "B3": "blue", "B4": "green",
    "B5": "gray", "B6": "green", "B7": "blue", "B8": "green",
    "C1": "blue", "C2": "green", "C3": "gray", "C4": "blue",
    "C5": "blue", "C6": "blue", "C7": "green", "C8": "blue",
    "C9": "blue", "C10": "green", "C11": "green", "C12": "gray"
}

coord = input("Введите координату:").upper

bird = parrots_map.get(coord, 'gray')

if bird == 'blue':
    print('Blue parrot')
elif bird == 'green':
    print('Green parrot')
else:
    print('This square is empty')'''