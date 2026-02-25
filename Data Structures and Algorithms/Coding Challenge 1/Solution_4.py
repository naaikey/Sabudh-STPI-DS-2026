# Given an array of N non-negative integers arr[] representing an elevation map where 
# the width of each bar is 1, compute how much water it is able to trap after rain. 

def trap_rain_water(arr):
    if not arr:
        return 0
        
    left, right = 0, len(arr) - 1
    left_max, right_max = arr[left], arr[right]
    trapped_water = 0
    
    while left < right:
        if left_max < right_max:
            left += 1
            left_max = max(left_max, arr[left])
            trapped_water += left_max - arr[left]
        else:
            right -= 1
            right_max = max(right_max, arr[right])
            trapped_water += right_max - arr[right]
            
    return trapped_water

if __name__ == "__main__":
    # Test Case 1:
    arr = [0,2, 0, 2,0]
    print(f"\nInput: arr[] = {arr}")
    result = trap_rain_water(arr)   
    print(f"Output: {result}")

    # Test Case 2:
    arr = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1, 0]
    print(f"\nInput: arr[] = {arr}")
    result = trap_rain_water(arr)
    print(f"Output: {result}")

    # User Input:
    arr = list(map(int, input("\nEnter the array elements separated by comma: ").split(",")))
    print(f"Input: arr[] = {arr}")  
    result = trap_rain_water(arr)
    print(f"Output: {result}")