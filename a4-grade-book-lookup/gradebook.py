# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 4: Student Grade Book Lookup
# Student Name: Chinmay Naga Sai Yalamati
# Date: 9/21/2026
# File: grade_book_lookup.py
#
# Description:
# Looks up a student in a grade book dictionary. If found,
# reports stats. If not found, offers to add the student.
# Uses: dictionaries, lists, sum(), len(), max(), sorted()
# =========================================================

# Create a dictionary with at least 3 students.
# Each value should be a list of at least 3 quiz scores.
gradebook = {   
# "Name": [score, score, score],
    "Maria": [85, 90, 78],
    "John": [92, 88, 95],
    "Sarah": [78, 85, 92]
}

name = input("Enter the student's name: ")

if name in gradebook:
    scores = gradebook[name]
    # your Step 3 code goes here
    # Compute the average using sum() and len()
    average = sum(scores) / len(scores)

    # Compute the highest score using max()
    highest = max(scores)
    # Compute the lowest score using min()
    lowest = min(scores)

    # There's no built-in for this — use a loop and a counter.
    above_cost = 0
    # Create a NEW list sorted highest-to-lowest.
    # Which function makes a new list instead of changing the original?
    for score in scores:
        if score > average:
            above_cost += 1

    sorted_scores = sorted(scores, reverse=True)

    # Print the full report — name, scores, average, highest,
    # above-average count, and the sorted list. Label everything clearly.

    print(f"Student: {name}")
    print(f"{name}'s Scores: {gradebook[name]}")
    print(f"Average Score: {average:.2f}")
    print(f"Highest Score: {highest}")
    print(f"Lowest Score: {lowest}")
    print(f"Number of Scores Above Average: {above_cost}")
    print(f"Sorted (highest to lowest): {sorted_scores}")

else:
    # your Step 4 code goes here
    # Tell the user the name wasn't found
    print(f"{name} not found in the grade book.")

    # Ask if they'd like to add this student (Y/N)
    choice = input("Would you like to add " + name + "? Enter (Y/N): ")

    if choice.upper() == "Y":
        # ask for scores as one comma-separated line
        # Example: 70,85,90
        scores_text = input("Enter the " + name + "'s scores, separated by commas: ")

        # split raw_scores on commas, then convert each
        # piece to an int to build a real list of numbers
        scores = []
        for score in scores_text.split(","):
            scores.append(int(score.strip()))
        average = sum(scores) / len(scores)
                
        highest = max(scores)
        lowest = min(scores)
                
                
        above_cost = 0
        for score in scores:
                if score > average:
                     above_cost += 1
                
                     sorted_scores = sorted(scores, reverse=True)

        # add the new student to gradebook
        gradebook[name] = scores

        print(name + " added!")
        # now run the SAME report logic from Step 3 on this student
        
        
        print(f"Student: {name}")
        print(f"{name}'s Scores: {gradebook[name]}")
        print(f"Average Score: {average:.2f}")
        print(f"Highest Score: {highest}")
        print(f"Lowest Score: {lowest}")
        print(f"Number of Scores Above Average: {above_cost}")
        print(f"Sorted (highest to lowest): {sorted_scores}")
