# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 7: Hero Builder Part 3
# Student Name: Chinmay Naga Sai Yalamati
# Date: 11/04/2026
# File: hero_builder_part3.py
#
# Description:
# Makes Hero Builder crash-proof with exceptions and
# assertions, and proves it with plain assert tests.
# Uses: try/except/else/finally, raise, assert, file I/O
# =========================================================
#
import random
SAVE_FILE = "hero_save.txt"

# ---------- A5 functions brought forward ----------
def roll_damage(weapon, bonus):
    # Assert = a bug in MY code (nobody types the bonus; main computes it)
    assert bonus >= 0, "Bonus can't be negative"
    return random.randint(1, 10) + bonus


def level_up(level, xp):
    # Need level * 100 XP to advance (swap in your A5 rule if different)
    if xp >= level * 100:
        return level + 1
    return level


# ---------- Bad-input handling ----------
# It keeps asking until the level is a whole number 1-20.
# Reminder: raise ValueError inside the try so ONE except
# handles both letters and out-of-range numbers.
def get_level():
    while True:
        try:
            level = int(input("Enter hero level (1-20): "))
            if level < 1 or level > 20:
                raise ValueError("level out of range")
            return level
        except ValueError:
            # Exception = bad USER input (letters, decimals, blanks, 25...)
            print("Invalid level. Enter a whole number from 1 to 20.")

# Same idea as get_level(), but 0 is allowed (the hero fled)
# and negative numbers are not.
def get_rounds():
    while True:
        try:
            rounds = int(input("Rounds fought (0 if the hero fled): "))
            if rounds < 0:
                raise ValueError("negative rounds")
            return rounds
        except ValueError:
            print("Invalid rounds. Enter a whole number, 0 or more.")


# ---------- Damage report ----------
# Two problems, two tools:
# - negative total = a bug in our code -> assert
# - zero rounds = can really happen -> try / except
def average_damage(total, rounds):
    assert total >= 0, "Total damage can't be negative"
    try:
        return total / rounds
    except ZeroDivisionError:
        return 0


# ---------- Load the hero ----------
# Load the saved hero record. Return None if the file is
# missing or its contents are malformed.
def load_hero(filename):
    try:
        with open(filename) as file:
            parts = file.readline().strip().split(",")
        if len(parts) != 4:
            raise ValueError("wrong number of fields")
# A damaged file has the wrong number of fields, so this
# line raises ValueError
    except FileNotFoundError:
        print("No saved hero found. Using a guest hero.")
        return None
    except ValueError:
        print("Save file is damaged. Using a guest hero.")
        return None
    else:
        return {"name": parts[0], "role": parts[1]}
    finally:
        print("Guild records check complete.")


# ---------- Battle ----------
# Use a for loop: call roll_damage once per round, print
# "Round N: <message>", add the damage to a running total,
# and return the total
def run_battle(weapon, bonus, rounds):
    total = 0
    for i in range(1, rounds + 1):
        damage = roll_damage(weapon, bonus)
        print(f"Round {i}: {weapon} deals {damage - bonus} + {bonus} bonus = {damage} damage!")
        total += damage
    return total


def print_report(hero, level, rounds, total, average, new_level):
    print("\n===== BATTLE REPORT =====")
    print(f"Hero: {hero['name']} the {hero['role']}")
    print(f"Level: {level}")
    print(f"Rounds fought: {rounds}")
    print(f"Total damage: {total}")
    print(f"Average damage per round: {round(average, 1)}")
# "LEVEL UP! <name> is now level <new_level>!"
    if new_level > level:
        print(f"LEVEL UP! {hero['name']} is now level {new_level}!")
    print("=========================")


# ---------- Tests (plain assert, no input needed) ----------
# Plain assert tests. No input() allowed in a test!
def test_average_zero_rounds():
    assert average_damage(50, 0) == 0

# To prove an error happens: call it inside try, set a flag
# in the except, then assert on the flag AFTER the try/except.
def test_average_negative_total():
    raised = False
    try:
        average_damage(-5, 3)
    except AssertionError:
        raised = True
    assert raised, "Negative total should raise AssertionError"


def test_level_up_boundary():
    assert level_up(1, 100) == 2   # exact XP needed
    assert level_up(1, 99) == 1    # one XP short


def run_tests():
    test_average_zero_rounds()
    test_average_negative_total()
    test_level_up_boundary()
    print("All tests passed!")


def main():
    run_tests()
    print("\nWelcome to Hero Builder Part 3: Battle Report!")
    hero = load_hero("hero.txt")
    if hero is None:
        hero = {"name": "Guest", "role": "Warrior"}
    level = get_level()
    rounds = get_rounds()
    total = run_battle("Sword", level // 5, rounds)
    average = average_damage(total, rounds)
    new_level = level_up(level, total * 10)
    print_report(hero, level, rounds, total, average, new_level)


main()
