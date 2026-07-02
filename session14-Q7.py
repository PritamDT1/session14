"""Q7. (Arithmetic Operations) 
Create two arrays: 
a = np.array([10, 20, 30, 40]) 
b = np.array([1, 2, 3, 4]) 
Perform and print: 
Addition, Subtraction, Multiplication, Division 
Element-wise power (**) 

Modulo operation (%) 
"""

print("Q7. (Arithmetic Operations) ")

import numpy as np

def main():
    a = np.array([10, 20, 30, 40]) 
    b = np.array([1, 2, 3, 4]) 
    print(f"Array 1:{a}")
    print(f"Array 2:{b}")
    print(f"Addition:{np.add(a,b)}")
    print(f"Subtraction:{np.subtract(a,b)}")
    print(f"Multiplication:{np.multiply(a,b)}")
    print(f"Division:{np.divide(a,b)}")
    
   
    
if __name__ == "__main__":
    main()