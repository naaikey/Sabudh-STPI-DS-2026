# problem_6_spiral_matrix.py

def spiral_order(matrix):
    if not matrix:
        return []
        
    result = []
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1
    
    while top <= bottom and left <= right:
        for j in range(left, right + 1):
            result.append(matrix[top][j])
        top += 1
        
        for i in range(top, bottom + 1):
            result.append(matrix[i][right])
        right -= 1
        
        if top <= bottom:
            for j in range(right, left - 1, -1):
                result.append(matrix[bottom][j])
            bottom -= 1
            
        if left <= right:
            for i in range(bottom, top - 1, -1):
                result.append(matrix[i][left])
            left += 1
            
    return result

if __name__ == "__main__":
    # Test Case 1:
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    print(f"\nInput: matrix = {matrix}")
    result = spiral_order(matrix)
    print(f"Output: {result}")

    # Test Case 2:
    matrix = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
    print(f"\nInput: matrix = {matrix}")    
    result = spiral_order(matrix)
    print(f"Output: {result}")

    # User Input:
    rows = int(input("\nEnter the number of rows in the matrix: ")) 
    cols = int(input("Enter the number of columns in the matrix: "))
    matrix = []     
    print(f"Enter {rows*cols} matrix elements row by row (separated by SPACE) pressing ENTER after each row:")
    for _ in range(rows):
        row = list(map(int, input().split()))
        matrix.append(row)  
    print(f"Input: matrix = {matrix}")    
    result = spiral_order(matrix)   
    print(f"Output: {result}")
