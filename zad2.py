numbers = [12, 45, 6, 72, 21, 8, 94, 57]
count_even = 0
sum_even = 0
count_odd = 0
sum_odd = 0
user_input = int(input("Unesite broj: "))
numbers.append(user_input)


for number in numbers:
    if number % 2 == 0:
        count_even += 1
        sum_even += number
    elif number % 2 != 0:
        count_odd += 1
        sum_odd += number
    else:
        continue

print("Broje parnih:", count_even)
print("Suma parnih:", sum_even)
print("Prosek parnih:", sum_even / count_even if count_even > 0 else 0)
print("________________________________________________")
print("Broje neparnih:", count_odd)
print("Suma neparnih:", sum_odd)
print("Prosek neparnih:", sum_odd / count_odd if count_odd > 0 else 0)