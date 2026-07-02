"""Q9. (Combined - Properties + Operations + Indexing) 
Generate a 6x6 matrix of random numbers using np.random.randn(). 
Print its shape, size, and dtype. 
Find the index of the maximum and minimum value. 
Extract the top-left 3x3 submatrix. 
Replace all negative numbers with their absolute value. 
Print the mean of the modified matrix. 
"""

print("Q9. (Combined - Properties + Operations + Indexing) ")

import numpy as np


def main():
   mat = np.random.randn(6,6)
   print(f"Matrix:\n{mat}")
   print(f"Shape:{mat.shape}")
   print(f"Size:{mat.size}")
   print(f"Dtype:{mat.dtype}")
   print(f"Maximum value:{np.max(mat)} index:{np.argmax(mat)} :{np.unravel_index(np.argmax(mat),mat.shape)}")
   print(f"Minimum value:{np.min(mat)} index:{np.argmin(mat)} :{np.unravel_index(np.argmin(mat),mat.shape)}")
   print(f"Top-left 3x3 submatrix:\n{mat[0:3,0:3]}")
   mat[mat<0] = np.abs(mat[mat<0])
   print(f"Modified Matrix:\n{mat}")
   print(f"Mean:{np.mean(mat)}")
   
   
    
if __name__ == "__main__":
    main()