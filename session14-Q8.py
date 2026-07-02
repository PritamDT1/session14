"""Q8. (Matrix Multiplication) 
Create two 3x3 matrices: 
A = np.array([[1,2,3],[4,5,6],[7,8,9]]) 
B = np.array([[9,8,7],[6,5,4],[3,2,1]]) 
Perform: 
Element-wise multiplication (*) 
Matrix multiplication (@ or np.dot()) 
Print both results and explain the difference in comments. 
"""

print("Q8. (Matrix Multiplication) ")

import numpy as np

def main():
    A = np.array([[1,2,3],[4,5,6],[7,8,9]]) 
    B = np.array([[9,8,7],[6,5,4],[3,2,1]]) 
    
    print(f"Matrix A:\n{A}")
    print(f"Matrix B:\n{B}")
    # Element-wise multiplication
    c = A*B
    print(f"Element-wise multipliction:\n{c}")
    print("-"*30)
    # Matrix multiplication
    d = np.dot(A,B)
    print(f"Matrix multiplication:\n{d}")
    
    """in element-wise multiplication, each element of the first matrix is multiplied by the corresponding 
    element and the on matrix multiplication the corresponding row is multiplied by the corresponding
    column and sum of the products is taken to form the new matrix and each row is multiplied by each
    column to form the new matrix"""
    
    
    
if __name__ == "__main__":
    main()