def threeSum(nums):
    """
    Finds all unique triplets [nums[i], nums[j], nums[k]] such that
    i != j != k and nums[i] + nums[j] + nums[k] == 0.
    """
    nums.sort()  # Sort to handle duplicates and use two-pointer approach
    result = []
    
    for i in range(len(nums) - 2):
        # Skip duplicate values for the first element of the triplet
        if i > 0 and nums[i] == nums[i-1]:
            continue
            
        left, right = i + 1, len(nums) - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            
            if total == 0:
                result.append([nums[i], nums[left], nums[right]])
                # Skip duplicate values for the second and third elements
                while left < right and nums[left] == nums[left + 1]:
                    left += 1
                while left < right and nums[right] == nums[right - 1]:
                    right -= 1
                left += 1
                right -= 1
            elif total < 0:
                left += 1
            else:
                right -= 1
    return result

if __name__ == "__main__":
    print("\nTest case 1:")
    arr1 = [-1,0,1,2,-1,-4]
    print("Input: nums =", arr1)
    print("Output:", threeSum(arr1))

    print("\nTest case 2:")
    arr2 = [0,1,1]
    print("Input: nums =", arr2)
    print("Output:", threeSum(arr2))

    print("\nTest case 3:")
    arr3 = [0,0,0]
    print("Input: nums =", arr3)
    print("Output:", threeSum(arr3))

    # User input
    nums = list(map(int, input("\nEnter array (comma separated): ").split(',')))
    print("Input: nums =", nums)    
    print("Output:", threeSum(nums))
