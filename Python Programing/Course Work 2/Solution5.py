def intToRoman(num):
    """
    Converts an integer to a Roman numeral based on decimal place values.
    """
    # Mapping values to symbols, including subtractive forms 
    val_map = [
        (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
        (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
        (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")
    ]
    
    roman_num = ""
    for value, symbol in val_map:
        # Subtract the value until it's smaller than the current symbol's value 
        while num >= value:
            roman_num += symbol
            num -= value
            
    return roman_num

if __name__ == "__main__":
    print("Test case 1:")
    print("Input: num = 3749")
    print("Output:", "\"" + intToRoman(3749) + "\"")  # Expected: MMMDCCXLIX

    print("\nTest case 2:")
    print("Input: num = 58")
    print("Output:", "\"" + intToRoman(58) + "\"")  # Expected: LVIII

    print("\nTest case 3:")
    print("Input: num = 1994")
    print("Output:", "\"" + intToRoman(1994) + "\"")  # Expected: MCMXCIV

    # User input
    num = int(input("\nEnter an integer(1 to 3999) to convert to Roman numeral: "))    
    print("Input: num =", num)
    print("Output:", "\"" + intToRoman(num) + "\"")
    #print(f'"{intToRoman(num)}"')
