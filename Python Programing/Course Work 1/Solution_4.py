num = int(input("Enter an Integer: "))
# Handle the case of 0 separately, as it has one digit
if num == 0:
    count = 1
else:
    count = 0
    # Take the absolute value to handle negative numbers correctly
    abs_num = abs(num)
    while abs_num > 0:
        count += 1
        abs_num //= 10
print(count)