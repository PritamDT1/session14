"""Q1. (Array Properties) 
Create a 2D array of shape (5, 6) filled with random integers between 10 and 100. Print the following: 
Shape of the array 
Total number of elements (size) 
Data type (dtype) 
"""

print("Q1. (Array Properties)")

import numpy as np

def main():
    print("Create a 2D array of shape (5, 6) filled with random integers between 10 and 100.")
    
    ar = np.random.randint(10,100,(5,6))
    print(f"Array:\n{ar}")
    print(f"--"*30)
    print(f"Shape of the array:{ar.shape}")
    print(f"Total number of elements:{ar.size}")
    print(f"Data type of the array:{ar.dtype}")
    print(f"Dimensions of the array:{ar.ndim}")
if __name__ == "__main__":
    main()