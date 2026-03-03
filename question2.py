import random

random_numbers = []

# create list of 10 random numbers between 1 and 100
for i in range(10):
    random_numbers.append(random.randint(1, 100))

print("Original list:", random_numbers)

# go through the list using index so we can modify elements
for i in range(len(random_numbers)):

    # if number is greater than 50,
    # replace it with random number between 20 and 30
    if random_numbers[i] > 50:
        random_numbers[i] = random.randint(20, 30)

    # if number is lower than 50,
    # replace it with the string "XX"
    elif random_numbers[i] < 50:
        random_numbers[i] = "XX"

print("Modified list:", random_numbers)