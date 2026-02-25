def count_pairs_with_sum(arr, K):
    """
    Counts pairs (i, j) such that arr[i] + arr[j] == K.
    Uses a frequency map to achieve O(N) time complexity.
    """
    count = 0
    freq = {}
    
    for x in arr:
        target = K - x
        # If the complement exists in the map, add its frequency to count
        if target in freq:
            count += freq[target]
            
        # Update the frequency of the current number
        freq[x] = freq.get(x, 0) + 1
        
    return count

if __name__ == "__main__":
    print("Test case 1:")
    print("Input: arr[] = [1,5,7,-1], sum = 6")
    print("Output:", count_pairs_with_sum([1,5,7,-1], 6))  # Expected: 2

    
    print("\nTest case 2:")
    print("Input: arr[] = [1,5,7,-1,5], sum = 6")
    print("Output:", count_pairs_with_sum([1,5,7,-1,5], 6))  # Expected: 3

    # User input
    arr = list(map(int, input("\nEnter array (comma separated): ").split(',')))
    K = int(input("Enter sum K: "))
    print("Input: arr[] =", arr, ", sum =", K)
    print("Output:", count_pairs_with_sum(arr, K))