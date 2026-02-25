def count_vowels_consonants(word):
    vowels = 'aeiouAEIOU'
    v_count = sum(1 for char in word if char in vowels)
    c_count = len(word) - v_count
    return f"vowel = {v_count}\nConsonants = {c_count}"

str = input("Enter a string: ")
print(count_vowels_consonants(str))