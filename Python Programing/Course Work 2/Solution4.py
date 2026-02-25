def chocolate_distribution(arr, m):
    """
    Finds the minimum difference between max and min chocolates given to m students.
    """
    if m == 0 or len(arr) == 0:
        return 0
    
    arr.sort() # Sort packets by chocolate count
    n = len(arr)
    
    if n < m:
        return -1 # Not enough packets for students
    
    min_diff = float('inf')
    
    # Check all possible windows of size m
    for i in range(n - m + 1):
        diff = arr[i + m - 1] - arr[i]
        if diff < min_diff:
            min_diff = diff
            
    return min_diff

if __name__ == "__main__":
    print("Test case 1:")
    print("Input: arr = [7,3,2,4,9,12,56], m = 3")
    print("Output: Minimum difference is", chocolate_distribution([7,3,2,4,9,12,56], 3))  # Expected: 2

    print("\nTest case 2:")
    print("Input: arr = [3,4,1,9,56,7,9,12], m = 5")
    print("Output: Minimum difference is", chocolate_distribution([3,4,1,9,56,7,9,12], 5))  # Expected: 6

    # User input
    arr = list(map(int, input("\nEnter chocolate counts (comma separated): ").split(',')))
    m = int(input("Enter number of students m: "))  
    print("Input: arr =", arr, ", m =", m)
    print("Output: Minimum difference is", chocolate_distribution(arr, m))