def romanToInt(s):
    """
    Converts a Roman numeral string to an integer, accounting for subtraction.
    """
    roman_map = {
        'I': 1, 'V': 5, 'X': 10, 'L': 50, 
        'C': 100, 'D': 500, 'M': 1000
    }
    
    total = 0
    n = len(s)
    
    for i in range(n):
        # If current value is less than the next value, subtract it 
        if i + 1 < n and roman_map[s[i]] < roman_map[s[i+1]]:
            total -= roman_map[s[i]]
        else:
            total += roman_map[s[i]]
            
    return total

if __name__ == "__main__":
    print("Test case 1:")
    print("Input: s = \"III\"")
    print("Output:", romanToInt("III"))      # Expected: 3

    print("\nTest case 2:")
    print("Input: s = \"LVIII\"") 
    print("Output:", romanToInt("LVIII"))    # Expected: 58

    print("\nTest case 3:")
    print("Input: s = \"MCMXCIV\"")
    print("Output:", romanToInt("MCMXCIV"))  # Expected: 1994

    # User input
    s = input("\nEnter a Roman numeral to convert to integer: ")
    print("Input: s =", "\"" + s + "\"")
    print("Output:", romanToInt(s))