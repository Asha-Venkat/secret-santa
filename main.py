import random
import os

def input_name(amount):
    while True:
        name = input(f"What is the name of person {amount} (first and last name)? ")
        if len(name.split(" ")) >= 2:
            return name
        else:
            print("Please type the first name and the last name.")

while True:
    try:
        names_count = int(input("How many people are there? "))
        break
    except ValueError:
        print("Please type an integer.")

names = [input_name(i + 1) for i in range(names_count)]
giftees = [name for name in names]


bad_match = True
while bad_match:
    bad_match = False
    matches = {}
    giftees = [name for name in names]
    for name in names:
        giftee = random.choice(giftees)
        if name.lower().split(" ")[-1] == giftee.lower().split(" ")[-1]:
            bad_match = True
        giftees.remove(giftee)
        matches[name] = giftee

for key in matches:
    os.system('cls' if os.name == 'nt' else 'clear')
    should_continue = input(f"If your name is {key}, press the \"enter\" key to continue. ")
    print(f"{key}: {matches[key]}")
    should_continue = input("Press \"enter\" to continue. ")

os.system('cls' if os.name == 'nt' else 'clear')