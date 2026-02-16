# run a loop 10000 times where random number is generated 1-6, count when doubles appear
# print percentage of all times that they are doubles

import random

length = 10000
sequence = [random.randint(1, 6) for i in range(10000)]

#this saves each number as a seperate num in array

# Count doubles
doubles_counter = 0

for i in range(length - 1):
    if sequence[i] == sequence[i + 1]:
        doubles_counter += 1

# Calculate percentage
percentage = (doubles_counter / 10000) * 100

# Results
print(f"Percentage of doubles: {percentage:.2f}%")

# Should be around 1/6 or 16.67