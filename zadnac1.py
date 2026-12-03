numbers = [12,45,6,72,21,8,94,57]
biggest = 0

for number in numbers:
    if number > biggest:
        biggest = number
    else:
        continue

print("The biggest number is:", biggest)