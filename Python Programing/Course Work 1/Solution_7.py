print("Enter a list of integers separated by a comma and a space:")
lst = list(map(int, input().split(', ')))

result = []
for i in range(1, len(lst), 2):
  result.append(lst[i])

print(result)