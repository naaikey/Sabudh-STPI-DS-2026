# Given an array of integers and a target sum k, find the length of the longest subarray that sums to k.

def longest_subarray_with_sum_k(arr, k):
    prefix_sum_map = {}
    current_sum = 0
    max_length = 0
    
    for i, num in enumerate(arr):
        current_sum += num
        
        if current_sum == k:
            max_length = i + 1
            
        if (current_sum - k) in prefix_sum_map:
            max_length = max(max_length, i - prefix_sum_map[current_sum - k])
            
        if current_sum not in prefix_sum_map:
            prefix_sum_map[current_sum] = i
            
    return max_length

if __name__ == "__main__":
    # Test Case 1:
    arr = [10, 5, 2, 7, 1, -10] 
    k = 15 
    print(f"Input: arr[] = {arr}, k = {k}")
    result = longest_subarray_with_sum_k(arr, k)
    print(f"Output: {result}")

    # Test Case 2:
    arr = [-5, 8, -14, 2, 4, 12]
    k = -5
    print(f"Input: arr[] = {arr}, k = {k}")  
    result = longest_subarray_with_sum_k(arr, k)
    print(f"Output: {result}")

    # Test Case 3:
    arr = [10, -10, 20, 30]
    k = 5
    print(f"Input: arr[] = {arr}, k = {k}")  
    result = longest_subarray_with_sum_k(arr, k)
    print(f"Output: {result}")

    # User Input:
    arr = list(map(int, input("Enter the array elements separated by comma: ").split(",")))
    k = int(input("Enter the target sum 'k': "))
    print(f"Input: arr[] = {arr}, k = {k}")      
    result = longest_subarray_with_sum_k(arr, k)
    print(f"Output: {result}")