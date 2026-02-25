# Given an integer array nums, return all the triplets [nums[i], nums[j], nums[k]],  
# such that i != j, i != k, and j != k, and nums[i] + nums[j] + nums[k] == 0.

def three_sum(nums):
    nums.sort()
    result = []
    n = len(nums)
    
    for i in range(n - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
            
        left, right = i + 1, n - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                result.append([nums[i], nums[left], nums[right]])
                
                while left < right and nums[left] == nums[left + 1]:
                    left += 1
                while left < right and nums[right] == nums[right - 1]:
                    right -= 1
                    
                left += 1
                right -= 1
                
    return result

if __name__ == "__main__":
    # Test Case 1:
    nums = [-1, 0, 1, 2, -1, -4]
    print(f"\nInput: nums = {nums}")
    result = three_sum(nums)
    print(f"Output: {result}")

    # Test Case 2:
    nums = [0, 1, 1]
    print(f"\nInput: nums = {nums}")    
    result = three_sum(nums)
    print(f"Output: {result}")

    # Test Case 3:
    nums = [0, 0, 0]    
    print(f"\nInput: nums = {nums}")    
    result = three_sum(nums)    
    print(f"Output: {result}")

    # User Input:
    nums = list(map(int, input("\nEnter the array elements separated by comma: ").split(",")))
    print(f"Input: nums = {nums}")      
    result = three_sum(nums)
    print(f"Output: {result}")