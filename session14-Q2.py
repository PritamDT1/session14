"""Q2. (Statistical Methods - Basic) 
Generate a 1D array of 20 random numbers between 1 and 50 using 
np.random.randint(). 
Print: 
Minimum value and its index (argmin) 
Maximum value and its index (argmax) 
Sum of all elements 
Mean and Standard Deviation 
"""

print("Q2. (Statistical Methods - Basic)")

import numpy as np

def main():
    print("Generating a 1D array of 20 random numbers between 1 and 50")
    
    ar = np.random.randint(1,50,20)
    print(f"Array:\n{ar}")
    print(f"--"*30)
    print(f"Minimum value:{np.min(ar)} and its index:{np.argmin(ar)}")
    print(f"Maximum value:{np.max(ar)} and its index:{np.argmax(ar)}")
    print(f"Sum of all elements:{np.sum(ar)}")
    print(f"Mean:{np.mean(ar)} and Standard Deviation:{np.std(ar)}")
    print(f"Data type of the array:{ar.dtype}")
    print(f"Dimensions of the array:{ar.ndim}")
if __name__ == "__main__":
    main()