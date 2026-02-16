# Write a script that gets 4 numbers w, x, y, z. Of w and x, find the smaller. Then of y and z, find the smaller
# print out final swapped values of w, x, y, z

w = input("Enter w value: ")
x = input("Enter x value: ")
y = input("Enter y value: ")
z = input("Enter z value: ")

temp = 0

print("Previous values: " + w, x, y, z)


if w < x:
    if y < z:
        temp = w      # w to temp val
        w = y         # change w to y
        y = temp      # change y to temp val
    else:
        temp = w      # w to temp val
        w = z         # change w to z
        z = temp      # change z to temp val
else:
    if y < z:
        temp = x      # w to temp val
        x = y         # change x to y
        y = temp      # change y to temp val
    else:
        temp = x      # w to temp val
        x = z         # change x to z
        z = temp      # change z to temp val

print("Swapped values: " + w, x, y, z)