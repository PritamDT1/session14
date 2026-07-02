"""Q3. (Statistical Methods on 2D Array) 
Create a 4x5 matrix of random integers between 20 and 80. 
For the entire matrix, print: 
Minimum and maximum value 
Sum of all elements 
Mean and Standard Deviation 
Then print the sum of each row and each column. 
"""

print("Q3. (Statistical Methods on 2D Array)")

import numpy as np

def main():
    print("Creating a 4x5 matrix of random integers between 20 and 80.")
    
    ar = np.random.randint(20,80,(4,5))
    print(f"Array:\n{ar}")
    print(f"--"*30)
    print(f"Shape of the array:{ar.shape}")
    print(f"Total number of elements:{ar.size}")
    print(f"Data type of the array:{ar.dtype}")
    print(f"Dimensions of the array:{ar.ndim}")
    print(f"Minimum value:{np.min(ar)} index:{np.unravel_index(np.argmin(ar), ar.shape)}")
    print(f"Maximum value:{np.max(ar)} index:{np.unravel_index(np.argmax(ar), ar.shape)}")
    print(f"Sum of all elements:{np.sum(ar)}")
    print(f"Mean:{np.mean(ar)} and Standard Deviation:{np.std(ar)}")
    print(f"Sum of each row:\n{np.sum(ar, axis=1)}")
    print(f"Sum of each column:\n{np.sum(ar, axis=0)}")
if __name__ == "__main__":
    main()