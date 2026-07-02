"""Q4. (Reshape) 
Create a 1D array containing numbers from 1 to 24 using np.arange(). 

Reshape it into (4, 6) 
Reshape it into (3, 8) 
Reshape it into (2, 3, 4) (3D array) 
Print all reshaped arrays with their shapes. 
"""

print("Q4. (Reshape)")

import numpy as np

def main():
    print("Creating a 1D array containing numbers from 1 to 24 using np.arange().")
    
    ar = np.arange(1,25)
    
    print(f"Array:\n{ar}")
    
    print(f"Reshaping into (4, 6):")
    
    try:
        ar = ar.reshape(4,6)
        print(f"Array:\n{ar}")
        print(f"Shape of the array:{ar.shape}")
        print(f"Dimensions of the array:{ar.ndim}")
        print(f"--"*30)
    
        print(f"Reshaping into (3, 8):")
        ar = ar.reshape(3,8)
        print(f"Array:\n{ar}")
        print(f"Shape of the array is:{ar.shape}")
        print(f"Dimensions of the array is:{ar.ndim}")
        print(f"--"*30)
    
        print(f"Reshaping into (2, 3, 4):")
        ar = ar.reshape(2,3,4)
        print(f"Array:\n{ar}")
        print(f"Shape of the array is:{ar.shape}")
        print(f"Dimensions of the array is:{ar.ndim}")
        print(f"--"*30)
    except ValueError as e:
       print(f"Error:{e} cannot reshape array.")
       
if __name__ == "__main__":
    main()
            