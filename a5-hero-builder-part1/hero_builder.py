# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 5: Hero Builder Toolkit
# Student Name: Chinmay Yalamati
# Date: 10/05/2026
# File: hero_builder.py
#
# Description:
# A menu-driven RPG toolkit: create a hero, roll for damage,
# and level up. No recursion anywhere in this program.
# Uses: functions, parameters, default parameters, return values
# =========================================================
import random




# Define create_hero with a name parameter and a role
# parameter that defaults to "Warrior"
def create_hero(name, role="Warrior"):
# return a string like "Zara the Warrior"
    return f"{name} the {role}"

# Define roll_damage with a weapon parameter and a bonus
# parameter that defaults to 0
def roll_damage(weapon, bonus = 0):
    # roll a random base damage from 1 to 10
    base = random.randint(1, 10)
    # return the total damage AND a message describing it
    # Example message: "Sword deals 10 + 5 bonus = 15 damage!"
    total = base + bonus
    return total, f"{weapon} deals {base} + {bonus} bonus = {total} damage!"

# Define level_up with a current_level parameter and an
# xp_earned parameter that defaults to 50
def level_up(current_level, xp_earned = 50):
    # figure out how much XP is needed (current_level * 100)
    xp_needed = current_level * 100
    # if xp_earned is enough, return current_level + 1
    # otherwise, return current_level unchanged
    if xp_earned >= xp_needed:
        return current_level + 1
    else:
        return current_level




# Loop until the player quits
playing = True
while playing:
    print("1) Create a Hero")
    print("2) Roll for Damage")
    print("3) Level Up")
    print("Q) Quit")

    choice = input("Choose an option: ")

    if choice == "1":
    # ask for a name, ask Y/N for default role,
    # call create_hero(), and print the result
        name = input("Enter hero name: ")
        default_role = input("Use default role (Warrior)? (Y/N): ")

        if default_role.upper() == "Y":
            hero = create_hero(name)
        else:
            role = input("Enter hero role: ")
            hero = create_hero(name, role)

        print(hero + " has entered the realm!")

    elif choice == "2":
        weapon = input("Enter weapon name: ")
        default_bonus = input("Use default bonus (0)? (Y/N): ")

        if default_bonus.upper() == "Y":
            message = roll_damage(weapon)
        else:
            bonus = int(input("Enter bonus damage: "))
            message = roll_damage(weapon, bonus)

        print(message)

    # ask for a weapon, ask Y/N for default bonus,
    # call roll_damage(), and print the result
    elif choice == "3":
        current_level = int(input("Enter current level: "))
        default_xp = input("Use default XP earned (50)? (Y/N): ")

        if default_xp.upper() == "Y":
            new_level = level_up(current_level)
        else:
            xp_earned = int(input("Enter XP earned: "))
            new_level = level_up(current_level, xp_earned)

        if new_level > current_level:
            print(f"Congratulations! You've leveled up to level {new_level}!")
        else:
            print(f"Not enough XP to level up. Still level {current_level}. Keep trying!")
        
    # ask for current level, ask Y/N for default XP,
    # call level_up(), and print the result
    elif choice.upper() == "Q":
        playing = False
        print("Farewell, adventurer!")
