# Given an array of integers, find the triplet having the maximum product and return the product.

import sys

def max_product_triplet(arr):
    if len(arr) < 3:
        return None
        
    max1 = max2 = max3 = -sys.maxsize - 1
    min1 = min2 = sys.maxsize
    
    for n in arr:
        if n > max1:
            max3 = max2
            max2 = max1
            max1 = n
        elif n > max2:
            max3 = max2
            max2 = n
        elif n > max3:
            max3 = n
            
        if n < min1:
            min2 = min1
            min1 = n
        elif n < min2:
            min2 = n
            
    # The triplet is either the 3 largest, or the 2 smallest (if negative) and the largest
    if (max1 * max2 * max3) > (min1 * min2 * max1):
        return (max3, max2, max1)
    else:
        return (min1, min2, max1)

if __name__ == "__main__":
    # Test Case 1:
    arr = [-4, 1, -8, 9, 6]
    print(f"\nInput: arr[] = {arr}")
    result = max_product_triplet(arr)
    print(f"Output: The triplet having the maximum product is {result}")

    # Test Case 2:
    arr = [1, 7, 2, -2, 5 ]
    print(f"\nInput: arr[] = {arr}")
    result = max_product_triplet(arr)   
    print(f"Output: The triplet having the maximum product is {result}")

    # User Input:
    arr = list(map(int, input("\nEnter the array elements separated by comma: ").split(",")))
    print(f"Input: arr[] = {arr}")  
    result = max_product_triplet(arr)
    print(f"Output: The triplet having the maximum product is {result}")