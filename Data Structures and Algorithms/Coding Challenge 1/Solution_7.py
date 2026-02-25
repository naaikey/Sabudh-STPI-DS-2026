"""
You are given two positive integer arrays spells and potions, of length n and m, 
respectively, where spells[i] represents the strength of the ith spell and potions[j] 
represents the strength of the jth potion. 
You are also given an integer success. A spell and potion pair is considered successful 
if the product of their strengths is at least success. 
Return an integer array pairs of length n, where pairs[i] is the number of potions that 
will form a successful pair with the ith spell. 
"""

import math
import bisect

def successful_pairs(spells, potions, success):
    potions.sort()
    m = len(potions)
    pairs = []
    
    for spell in spells:
        target = math.ceil(success / spell)
        idx = bisect.bisect_left(potions, target)
        pairs.append(m - idx)
        
    return pairs

if __name__ == "__main__":
    # Test Case 1:
    spells = [5, 1, 3]
    potions = [1, 2, 3, 4, 5]
    success = 7
    print(f"Input: spells = {spells}, potions = {potions}, success = {success}")
    result = successful_pairs(spells, potions, success)
    print(f"Output: {result}")

    # Test Case 2:
    spells = [3, 1, 2]
    potions = [8, 5, 8]
    success = 16
    print(f"\nInput: spells = {spells}, potions = {potions}, success = {success}")    
    result = successful_pairs(spells, potions, success) 
    print(f"Output: {result}")

    # User Input:
    spells = list(map(int, input("\nEnter the spells strengths separated by comma: ").split(",")))
    potions = list(map(int, input("Enter the potions strengths separated by comma: ").split(",")))
    success = int(input("Enter the success threshold: "))   
    print(f"Input: spells = {spells}, potions = {potions}, success = {success}")    
    result = successful_pairs(spells, potions, success) 
    print(f"Output: {result}")