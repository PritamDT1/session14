"""Q6. (Advanced Indexing) 
Create a 5x5 matrix of random integers between 1 and 100. 
Print the diagonal elements 
Print elements greater than 50 
Replace all elements less than 30 with 0 
Print the modified array 
"""

print("Q6. (Advanced Indexing)")

import numpy as np

def main():
    mat = np.random.randint(1,100,(5,5))
    print(f"Matrix:\n{mat}")
    print(f"Diagonal Elements:{np.diagonal(mat)}")
    print(f"Elements greater than 50:{mat[mat>50]}")
    mat[mat<30] = 0
    print(f"Modified Matrix:\n{mat}")
    
if __name__ == "__main__":
    main()