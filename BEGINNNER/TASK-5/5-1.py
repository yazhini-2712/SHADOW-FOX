import random

count_6 = 0
count_1 = 0
two_sixes = 0
previous_roll = 0

for i in range(20):
    roll = random.randint(1, 6)
    print("Roll", i + 1, ":", roll)

    if roll == 6:
        count_6 += 1

    if roll == 1:
        count_1 += 1

    if previous_roll == 6 and roll == 6:
        two_sixes += 1

    previous_roll = roll

print("\nNumber of times rolled 6:", count_6)
print("Number of times rolled 1:", count_1)
print("Number of times rolled two 6s in a row:", two_sixes)

#Note: The output will be different each time because the dice rolls are random.
