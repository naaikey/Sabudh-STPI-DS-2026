while True:
  N = int(input("Enter a non-negative integer: "))
  if N < 0:
    print(f"Invalid Input, received: {N}")
  else:
    squares = [i**2 for i in range(N)]
    print(squares)
    break