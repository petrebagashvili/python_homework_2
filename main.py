# სავარჯიშო 1
loop = True
counter = 0
chosen_items = []
print("rocket - 15000$, ship - 25000$, helmet - 5000$ ")
while loop:
    chosen = input("Choose: ").lower()
    chosen_items.append(chosen)
    if chosen == "rocket":
        counter += 15000
        print("price is ", counter)
    elif chosen == "ship":
        counter += 25000
        print("price is ", counter)
    else:
        counter += 5000
        print("price is ", counter)
    stop = input("Do you want to stop? (y/n): ").lower()
    if stop == "y":
        loop = False
        print("Thank you for playing!")
        print("Chosen items:")
        for item in chosen_items:
            print(item)

        print("Total price:", counter)
        print("Thank you for playing!")

    else:
        loop = True
        print("print continue choosing!")

# სავარჯიშო 2

i = 1
while i <= 20:
    if i % 2 == 0:
        print(f'{i} is even')
    else:
        print(f'{i} is odd')
    i += 1
for i in range(1, 21):
    if i % 2 == 0:
        print(f"{i} is even")
    else:
        print(f"{i} is odd")

# სავარჯიშო 3
Students = {
    "ana": [89, 66, 12, 75, 11],
    "giorgi": [67, 72, 90, 91, 55],
    "levant": [49, 36, 88, 98, 34],
    "veronika": [99, 88, 32, 65, 99],
    "nika": [77, 81, 41, 73, 99]
}
print(Students)
for name,grade in Students.items():
    average = sum(grade) / len(grade)
    print(f"{name} is {average:.2f}")
    if average >= 91 and average <= 100:
        print(f"{name} is greater than 90 and is A")
    elif average >= 81 and average <= 90:
        print(f"{name} is greater than 80 and is B")
    elif average >= 71 and average <= 80:
        print(f"{name} is greater than 70 and is C")
    elif average >= 61 and average <= 70:
        print(f"{name} is greater than 60 and is D")
    elif average >= 51 and average <= 60:
        print(f"{name} is greater than 50 and is E")
    else:
        print(f"{name} is F")

# სავარჯიშო 4

loop = True
while loop:
    chosen_age = input("input your age: ")
    if chosen_age.isdigit():
        chosen_age = int(chosen_age)
        current_year = 2026
        birth_year = current_year - chosen_age
        print("Your birth year is:", birth_year)
        break

    else:
        print("Please enter only numbers!")
        loop = False

# სავარჯიშო 5

mylist = range(100)

i = 0
while i < len(mylist):
    square = mylist[i] ** 2
    cube = mylist[i] ** 3

    print(f"Number: {mylist[i]} | Square: {square} | Cube: {cube}")
    i += 1

# სავარჯიშო 6

for i in range(1, 11):
    for j in range(1, 11):
        print(i * j, end=' ')

# სავარჯიშო 7

numbers = ["1", "2", "3", "4"]
total = 0

for n in numbers:
    total += int(n)
    print("Total:", total)

# ნამბერსში რიცხვები სტრინგია და ტოტალით ვერ შეკრებს ინტს და სტრინგს

# სავარჯიშო 8

data = ["5", 0, "3", True, "", 2, "x", False]
total = 0
for n in data:
    if type(n) == int:
        total += n
    elif type(n) == str and n.isdigit():
        total += int(n)

print("Total:", total)

# სავარჯიშო 9



transactions = {
"გიო": "100",
"ნიკა": 50,
"აკაკი": "30a",
"ლევანი": 0,
"ანა": "70",
"მარი": True
}
total = 0
for value in transactions.values():
    if type(value) == str and value.isdigit():
        value = int(value)
        total += value
    elif type(value) == int:
        total += value
    elif type(value) == bool and value == "True":
        value = int(value)
        total += value


print("Total:", total)

# სავარჯიშო 10



import random

my_chosen = random.randint(0, 51)
guesses = 0
while True:
    guess = input("Guess: ")

    if not guess.isdigit():
        print("Please enter only numbers!")
        continue

    guess = int(guess)

    if guess < 0 or guess > 51:
        print("number is out of range")
        continue

    if guess == my_chosen:
        print("Correct!")
        break
    elif guess < my_chosen:
        print("Sorry, your guess is too low.")
        guesses += 1
    else:
        print("Sorry, your guess is too high.")
        guesses += 1



