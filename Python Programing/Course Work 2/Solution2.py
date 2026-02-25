def rearrange_array(arr):
    """
    Rearranges the array so negatives come before positives.
    Uses an approach similar to insertion sort to maintain relative order 
    without using extra arrays or hash tables.
    """
    n = len(arr)
    for i in range(1, n):
        key = arr[i]
        
        # If the current element is positive, do nothing
        if key >= 0:
            continue
            
        # If current element is negative, shift positive elements to the right
        j = i - 1
        while j >= 0 and arr[j] >= 0:
            arr[j + 1] = arr[j]
            j -= 1
        
        # Place the negative element in its correct position
        arr[j + 1] = key
    return arr

if __name__ == "__main__":
    arr1 = [-12,11,-13,-5,6,-7,5,-3,-6]
    print("Test case 1:")
    print("Input:", arr1)
    print("Output:", rearrange_array(arr1))
    
    arr2 = [-12,11,13,-5,6,-7,5,-3,8]
    print("\nTest case 2:")
    print("Input:", arr2)
    print("Output:", rearrange_array(arr2))

    # User input
    nums = list(map(int, input("\nEnter array (comma separated): ").split(',')))
    print("Input:", nums)    
    print("Output:", rearrange_array(nums))
