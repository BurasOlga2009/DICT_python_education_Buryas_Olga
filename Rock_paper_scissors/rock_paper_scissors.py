winning_options = {
    "rock": "paper",
    "paper": "scissors",
    "scissors": "rock",
}
user_choice = input().strip().lower()
if user_choice in winning_options:
    computer_choice = winning_options[user_choice]
    print(f"Sorry, but the computer chose {computer_choice}")

import random
options = ["rock", "paper", "scissors"]
beats = {
    "rock": "scissors",
    "scissors": "paper",
    "paper": "rock",
}
user_choice = input().strip().lower()
computer_choice = random.choice(options)
if user_choice == computer_choice:
    print(f"There is a draw ({computer_choice})")
elif beats.get(user_choice) == computer_choice:
    print(f"Well done. The computer chose {computer_choice} and failed")
else:
    print(f"Sorry, but the computer chose {computer_choice}")

import random
options = ["rock", "paper", "scissors"]
beats = {
    "rock": "scissors",
    "scissors": "paper",
    "paper": "rock",
}
while True:
    user_input = input().strip()

    if user_input == "!exit":
        print("Bye!")
        break

    user_choice = user_input.lower()

    if user_choice not in options:
        print("Invalid input")
        continue

    computer_choice = random.choice(options)

    if user_choice == computer_choice:
        print(f"There is a draw ({computer_choice})")
    elif beats[user_choice] == computer_choice:
        print(f"Well done. The computer chose {computer_choice} and failed")
    else:
        print(f"Sorry, but the computer chose {computer_choice}")

import random
options = ["rock", "paper", "scissors"]
beats = {
    "rock": "scissors",
    "scissors": "paper",
    "paper": "rock",
}
def load_rating(player_name):
    try:
        with open("rating.txt", "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split()
                if len(parts) == 2 and parts[0] == player_name:
                    return int(parts[1])
    except FileNotFoundError:
        pass
    return 0
user_name = input("Enter your name: ").strip()
print(f"Hello, {user_name}")
score = load_rating(user_name)
while True:
    user_input = input().strip()

    if user_input == "!exit":
        print("Bye!")
        break

    if user_input == "!rating":
        print(f"Your rating: {score}")
        continue

    user_choice = user_input.lower()

    if user_choice not in options:
        print("Invalid input")
        continue

    computer_choice = random.choice(options)

    if user_choice == computer_choice:
        score += 50
        print(f"There is a draw ({computer_choice})")
    elif beats[user_choice] == computer_choice:
        score += 100
        print(f"Well done. The computer chose {computer_choice} and failed")
    else:
        print(f"Sorry, but the computer chose {computer_choice}")

import random
default_options = ["rock", "paper", "scissors"]
def load_rating(player_name):
    try:
        with open("rating.txt", "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split()
                if len(parts) == 2 and parts[0] == player_name:
                    return int(parts[1])
    except FileNotFoundError:
        pass
    return 0
def get_defeated_options(choice, options):
    idx = options.index(choice)
    ordered = options[idx + 1 :] + options[:idx]
    half = len(ordered) // 2
    return ordered[half:]
user_name = input("Enter your name: ").strip()
print(f"Hello, {user_name}")
score = load_rating(user_name)
raw_options = input().strip()
if raw_options:
    options = [item.strip().lower() for item in raw_options.split(",") if item.strip()]
else:
    options = default_options.copy()
print("Okay, let's start")
while True:
    user_input = input().strip()

    if user_input == "!exit":
        print("Bye!")
        break

    if user_input == "!rating":
        print(f"Your rating: {score}")
        continue

    user_choice = user_input.lower()

    if user_choice not in options:
        print("Invalid input")
        continue

    computer_choice = random.choice(options)
    defeats = get_defeated_options(user_choice, options)

    if user_choice == computer_choice:
        score += 50
        print(f"There is a draw ({computer_choice})")
    elif computer_choice in defeats:
        score += 100
        print(f"Well done. The computer chose {computer_choice} and failed")
    else:
        print(f"Sorry, but the computer chose {computer_choice}")
