# TEST 

# class Desserts:
#     # Initialising the attributes
#     def __init__(self, dessert_name, yum_meter):
#         self.dessert_name = dessert_name
#         self.yum_meter = yum_meter
#     # Getting dessert info
#     def get_dessert_info(self):
#         return f"Name: {self.dessert_name}, Yum meter: {self.yum_meter}"

# # Creating an instance called apple
# apple = Desserts(dessert_name="Apple", yum_meter=12)

# print(apple.get_dessert_info())


# TASK 1


# class Create_character:
#     on_a_trip = False

#     def __init__(self, char_name, char_health, char_dmg, char_class):
#         self.char_name = char_name
#         self.char_health = char_health
#         self.char_dmg = char_dmg
#         self.char_class = char_class

    
#     def print_info(self):
#         return f"Name: {self.char_name}, Class: {self.char_class}, Health: {self.char_health}, Damage: {self.char_dmg}"

#     @classmethod
#     def go_on_a_trip(cls):
#         cls.on_a_trip = not cls.on_a_trip
#         return "Character went on a trip"

#     @classmethod
#     def go_back(cls):
#         cls.on_a_trip = not cls.on_a_trip
#         return "Character came back"

#     def start_training(self):
#         self.char_health += 5
#         self.char_dmg += 10
#         return "Character trained their skills."
    
#     def battle(self):
#         return f"--- Character is getting ready to fight! ---\nCurrent attributes:\nHealth: {self.char_health}\nDamage: {self.char_dmg}"
    

# newChar = Create_character("Zhuhrik", 100, 50, "Archer")
# newChar.start_training()
# newChar.start_training()
# print(newChar.print_info())


# TASK 2

# class Room:
#     items = []
#     square = 0


#     def __init__(self, name, square):
#         self.name = name
#         self.is_locked = False
#         self.theme = None
#         Room.square = square

#     def print_items(self):
#         print(f"All items in the room({self.name}): {', '.join(self.items)}")

#     def add_items(self, *item):
#         self.items.extend(item)

#     def del_item(self, item):
#         if item in self.items:
#             self.items.remove(item)
#             print(f"All items in the room: {', '.join(self.items)}")
#         else:
#             print(f"There's no item like {item}")
            
#     def find_item(self, item):
#         if item in self.items:
#             print(f"Item found: {item}")
#         else:
#             print(f"There's no item like {item}")

#     @classmethod
#     def get_square(cls):
#         return f"Room square: {cls.square}"
    
#     def lock_room(self):
#         self.is_locked = True
#         return "Room got locked"
    
#     def unlock_room(self):
#         self.is_locked = False
#         return "Room got unlocked"
    
#     def define_if_is_locked(self):
#         return f"Room is locked: {self.is_locked} \nRoom is unlocked: {not self.is_locked}"
    
#     def get_items_starting_with(self, letter):
#         new_array = [item for item in self.items if item.startswith(letter)]
#         return new_array
    
#     def count_specific_item(self, lf_item):
#         amount = 0
#         for item in self.items:
#             if item == lf_item:
#                 amount += 1
#         return f"Amount of {item} is: {amount}"
    
#     def set_room_theme(self, theme):
#         self.theme = theme
#         return f"Room theme: {self.theme}"


# new_room = Room("Living room", 25)
# new_room.add_items("Ass", "Apple", "Banana", "TV-set", "Ass", "Ass")
# new_room.print_items()
# new_room.find_item("Ass")
# print(Room.get_square())
# new_room.lock_room()
# print(new_room.define_if_is_locked())
# new_room.unlock_room()
# print(new_room.define_if_is_locked())
# print(new_room.get_items_starting_with("A"))
# print(new_room.count_specific_item("Ass"))
# print(new_room.set_room_theme("Fart room"))


# TASK 3


# Конструктор для задания начальных параметров.
# Минимум 3-4 метода, в каждом должна быть проверка.
# Использование атрибутов экземпляра класса.
# Пример работы программы с 2-3 объектами вашего класса.

class Bar:
    lvl_multiplier = 1.5

    def __init__(self, name, damage, health, speed):
        self.name = name
        self.damage = damage
        self.health = health
        self.speed = speed
        self.attribute_array = [self.damage, self.health, self.speed]
        Bar.lvl_multiplier = 1.5

    def check_attributes(self):
        return f"Current attributes:\ndamage: {self.damage}\nhealth: {self.health}\nspeed: {self.speed}"
    
    def level_up(self):
        self.damage *= self.lvl_multiplier
        self.health *= self.lvl_multiplier
        self.speed *= self.lvl_multiplier

        self.attribute_array = [self.damage, self.health, self.speed]

    def fight(self):
        return f"-- NIGGERS ARE GONNA FIGHT --\nCurrent attributes: {self.attribute_array}"
        


new_nation_jew = Bar("Jew", 1, 1, 10)
new_nation_jew.level_up()
print(new_nation_jew.check_attributes())
print(f"{new_nation_jew.attribute_array}")