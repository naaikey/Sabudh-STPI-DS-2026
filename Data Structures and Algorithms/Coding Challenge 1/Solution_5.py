# Given an array of integers nums, find the next permutation of nums. 
# The replacement must be in place and use only constant extra memory. 

def next_permutation(nums):
    n = len(nums)
    i = n - 2
    
    while i >= 0 and nums[i] >= nums[i + 1]:
        i -= 1
        
    if i >= 0:
        j = n - 1
        while j > i and nums[j] <= nums[i]:
            j -= 1
        nums[i], nums[j] = nums[j], nums[i]
        
    left, right = i + 1, n - 1
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1
        
    return nums

if __name__ == "__main__":
    # Test Case 1:
    nums = [1, 2, 3]
    print(f"\nInput: nums = {nums}")
    result = next_permutation(nums)
    print(f"Output: {result}")

    # Test Case 2:
    nums = [3, 2, 1]
    print(f"\nInput: nums = {nums}")    
    result = next_permutation(nums)
    print(f"Output: {result}")

    # Test Case 3:
    nums = [1, 1, 5]    
    print(f"\nInput: nums = {nums}")    
    result = next_permutation(nums) 
    print(f"Output: {result}")

    # User Input:
    nums = list(map(int, input("\nEnter the array elements separated by comma: ").split(",")))
    print(f"Input: nums = {nums}")      
    result = next_permutation(nums) 
    print(f"Output: {result}")