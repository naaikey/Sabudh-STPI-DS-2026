def remove_duplicates(input_str):
    seen = set()
    result = []
    for char in input_str:
        if char not in seen:
            seen.add(char)
            result.append(char)
    return "".join(result)

input_str = input("Enter a string: ")
print(remove_duplicates(input_str))