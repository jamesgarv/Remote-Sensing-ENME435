# User enters 10 numbers
# Print 2 smallest numbers (exclude duplicates)

numbers = []
for i in range(10):
    user_input = input(f"Enter number {i+1} of 10: ")
    # Convert to integer (or float if you want decimals)
    numbers.append(int(user_input))

print("All numbers received: ", numbers)

# Can remove duplicates using set then convert back into a list
unique_numbers = list(set(numbers))

# Sort the unique numbers
unique_numbers.sort()

# len measures length of array

if len(unique_numbers) >= 2:
    result = [unique_numbers[0], unique_numbers[1]]
    print("The two smallest numbers are: ", result)

elif len(unique_numbers) == 1:
    result = [unique_numbers[0]]
    print(f"smallest number is: ", result)