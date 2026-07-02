"""Q10. (Mini Project - Student Performance Analysis) 
Create a NumPy-based Student Marks Analyzer: 
Generate a 2D array of shape (10 students × 5 subjects) with random marks between 30 and 100. 
Print the array. 
For each student, calculate total marks and average. 
Find the student with highest and lowest total marks (use argmax/argmin).
Calculate overall class mean and standard deviation. 
Reshape the array if needed and demonstrate indexing to extract marks of top 3 students. 
Add proper comments explaining each step. 
"""

print("Q10. (Mini Project - Student Performance Analysis) ")

import numpy as np


def main():
   print("NumPy-based Student Marks Analyzer")
   print(f"Generating a 2D array of shape (10 students × 5 subjects) with random marks between 30 and 100.")
   marks = np.random.randint(30,101,(10,5))
   print(f"Marks Array:\n{marks}")
   for i in range(10):
       total = np.sum(marks[i])
       print(f"Student {i+1} Total Marks: {total}\n Average Marks: {total/5}")
       
   hstd = np.argmax(np.sum(marks,axis=1))
   lstd = np.argmin(np.sum(marks,axis=1))
   print(f" Highest Student           :{hstd+1}   :Marks     :{marks[hstd]} ")
   print(f"Lowest Student             :{lstd+1}   :Marks     :{marks[lstd]}")
   print(f"Mean of the class:{np.mean(marks)}")
   print(f"Standard Deviation of the class:{np.std(marks)}")
   
   top3 = np.argsort(np.sum(marks,axis=1))[-3:]
   print(f"Marks of the top 3 students:\n{marks[top3]}")  
   print(f"Reshaping the array to 5x10 :")
   marks = marks.reshape(5,10)  
   print(f"Array:{marks}")
    
if __name__ == "__main__":
    main()