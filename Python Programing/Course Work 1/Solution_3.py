print("Enter a list of integers separated by a comma and a space:")
numbers = list(map(int, input().split(', ')))
result_list = []
for num in numbers:
    if num > 500:
        break
    if num % 5 == 0:
        if num <= 150:
            result_list.append(num)
print(result_list)