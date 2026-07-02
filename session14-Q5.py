"""Q5. (NumPy Indexing - 1D & 2D) 
Create the following array: 
Python 
arr = np.array([[10, 20, 30, 40], 
[50, 60, 70, 80], 
[90, 100, 110, 120]]) 
Perform the following indexing: 
Extract first row 
Extract last column 
Extract center 2x2 submatrix 
Extract all even numbers from the array using boolean indexing 
"""

print("Q5. (NumPy Indexing - 1D & 2D)")

import numpy as np

def main():
    print("Creating a 2D array:")
    arr = np.array([[10, 20, 30, 40],
                    [50, 60, 70, 80],
                    [90, 100, 110, 120]])
    print(f"Array:\n{arr}")

    print(f"First row:{arr[0]}")
    print(f"Last Column:{arr[:,-1]}")
    print(f"Center 2x2 submatrix:\n{arr[1:3,1:3]}")
    print(f"All Even:{arr[arr%2==0]}")
   
    
    
if __name__ == "__main__":
    main()
            
