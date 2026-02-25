def rotate_matrix(matrix):
    """
    Rotates an n x n matrix 90 degrees clockwise in-place.
    Step 1: Transpose the matrix.
    Step 2: Reverse each row.
    """
    n = len(matrix)
    
    # Step 1: Transpose (swap rows and columns)
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
            
    # Step 2: Reverse each row
    for i in range(n):
        matrix[i].reverse()
        
    return matrix

if __name__ == "__main__":
    print("Test case 1:")
    matrix1 = [[1,2,3],[4,5,6],[7,8,9]]
    print("Input: matrix =", matrix1)
    print("Output:", rotate_matrix(matrix1))
    
    print("\nTest case 2:")
    matrix2 = [[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]]
    print("Input: matrix =", matrix2)
    print("Output:", rotate_matrix(matrix2))

    # User input
    n = int(input("\nEnter the size of the matrix 'n': "))
    matrix = []
    print("Enter the matrix row by row (comma separated):") 
    for i in range(n):
        row = list(map(int, input().split(',')))
        matrix.append(row)  
    print("Input: matrix =", matrix)    
    print("Output:", rotate_matrix(matrix))