import time

def magic_square(matrix):
    '''This function checks if a given matrix is a magic square'''
    size = len(matrix[0])
    sum_list = []
    # Vertical sum
    for col in range(size):
        sum_list.append(sum(row[col] for row in matrix))
    # Horizontal sum
    sum_list.extend([sum(lines) for lines in matrix])
    # Diagonal sum (top-left to bottom-right)
    result1 = 0
    for i in range(0, size):
        result1 += matrix[i][i]
    sum_list.append(result1)
    # Diagonal sum (top-right to bottom-left)
    result2 = 0
    for i in range(size-1, -1, -1):
        result2 += matrix[i][size-1-i]
    sum_list.append(result2)
    # Check if all sums are equal
    if len(set(sum_list)) > 1:
        return False
    return True

if __name__ == '__main__':
    # Manually defined list of 10 3x3 matrices (extend to 350 by adding more permutations)
    matrices = [
        [[8, 3, 4], [1, 5, 9], [6, 7, 2]],  # Magic square (sum = 15)
        [[1, 2, 3], [4, 5, 6], [7, 8, 9]],  # Not a magic square
        [[6, 1, 8], [7, 5, 3], [2, 9, 4]],  # Magic square (sum = 15)
        [[2, 7, 6], [9, 5, 1], [4, 3, 8]],  # Magic square (sum = 15)
        [[9, 4, 5], [6, 7, 2], [1, 8, 3]],  # Not a magic square
        [[4, 9, 2], [3, 5, 7], [8, 1, 6]],  # Magic square (sum = 15)
        [[5, 6, 7], [8, 9, 1], [2, 3, 4]],  # Not a magic square
        [[3, 8, 1], [5, 4, 9], [7, 2, 6]],  # Not a magic square
        [[7, 2, 9], [5, 6, 1], [3, 4, 8]],  # Not a magic square
        [[6, 7, 2], [1, 5, 9], [8, 3, 4]]   # Magic square (sum = 15)
    ]
    
    # To reach 350 matrices, you can manually add more unique permutations of numbers 1-9
    # For example, continue adding matrices like:
    # [[2, 9, 4], [7, 5, 3], [6, 1, 8]], [[8, 1, 6], [3, 5, 7], [4, 9, 2]], etc.
    # Note: There are only 8 valid 3x3 magic squares (up to rotation/reflection), so to reach 350,
    # you would include many non-magic squares or repeat configurations.
    
    # Measure execution time
    start_time = time.time()
    
    # Check each matrix
    magic_count = 0
    for i, matrix in enumerate(matrices):
        if magic_square(matrix):
            magic_count += 1
            print(f"Matrix {i+1} is a magic square:")
            for row in matrix:
                print(row)
        else:
            print(f"Matrix {i+1} is not a magic square")
    
    end_time = time.time()
    
    # Print results
    print(f"\nTotal magic squares found: {magic_count} out of {len(matrices)}")
    print(f"Execution time: {end_time - start_time:.6f} seconds")