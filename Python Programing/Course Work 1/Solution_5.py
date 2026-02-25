def sum_of_series(n):
    total_sum = 0
    current_term = 0
    for _ in range(n):
        current_term = current_term * 10 + 2
        total_sum += current_term
    return total_sum

n = int(input("Enter a number: "))
if n >= 0:
  print(sum_of_series(n))
else:
  # Dealing with negative integers as input
  print("Invalid Number")