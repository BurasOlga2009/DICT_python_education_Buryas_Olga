import random
a = random.randint(2, 9)
b = random.randint(2, 9)
op = random.choice(["+", "-", "*"])
print(f"{a} {op} {b}")
user_answer = int(input().strip())
if op == "+":
    right_answer = a + b
elif op == "-":
    right_answer = a - b
else:
    right_answer = a * b
if user_answer == right_answer:
    print("Right!")
else:
    print("Wrong!")

import random
correct_count = 0
for _ in range(5):
    a = random.randint(2, 9)
    b = random.randint(2, 9)
    op = random.choice(["+", "-", "*"])

    print(f"{a} {op} {b}")

    while True:
        user_input = input().strip()
        try:
            user_answer = int(user_input)
            break
        except ValueError:
            print("Incorrect format.")

    if op == "+":
        right_answer = a + b
    elif op == "-":
        right_answer = a - b
    else:
        right_answer = a * b

    if user_answer == right_answer:
        print("Right!")
        correct_count += 1
    else:
        print("Wrong!")
print(f"Your mark is {correct_count}/5.")

import random
def read_int_with_retry():
    while True:
        user_input = input().strip()
        try:
            return int(user_input)
        except ValueError:
            print("Incorrect format.")
def choose_level():
    prompt = (
        "Which level do you want? Enter a number:\n"
        "1 - simple operations with numbers 2-9\n"
        "2 - integral squares of 11-29"
    )
    while True:
        print(prompt)
        level = input().strip()
        if level in ("1", "2"):
            return level
        print("Incorrect format.")
def generate_task(level):
    if level == "1":
        a = random.randint(2, 9)
        b = random.randint(2, 9)
        op = random.choice(["+", "-", "*"])
        question = f"{a} {op} {b}"
        if op == "+":
            answer = a + b
        elif op == "-":
            answer = a - b
        else:
            answer = a * b
        return question, answer
    else:
        num = random.randint(11, 29)
        return str(num), num * num
def get_level_description(level):
    if level == "1":
        return "simple operations with numbers 2-9"
    return "integral squares of 11-29"
def main():
    level = choose_level()
    correct_count = 0
    total_questions = 5

    for _ in range(total_questions):
        question, right_answer = generate_task(level)
        print(question)
        user_answer = read_int_with_retry()
        if user_answer == right_answer:
            print("Right!")
            correct_count += 1
        else:
            print("Wrong!")

    print(f"Your mark is {correct_count}/{total_questions}.")
    print("Would you like to save your result to the file? Enter yes or no.")
    save_answer = input().strip()

    if save_answer in ("yes", "YES", "y", "Yes"):
        print("What is your name?")
        name = input().strip()
        description = get_level_description(level)
        record = f"{name}: {correct_count}/{total_questions} in level {level} ({description}).\n"
        with open("results.txt", "a", encoding="utf-8") as file:
            file.write(record)
        print('The results are saved in "results.txt".')
if __name__ == "__main__":
    main()