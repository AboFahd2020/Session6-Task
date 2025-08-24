import numpy as np
A = np.array([10, 20, 30, 40, 50])
B = np.array([5, 4, 3, 2, 1])
print(f"Array A: {A}")
print(f"Array B: {B}")
print(f"Shape of A: {A.shape}")
print(f"Shape of B: {B.shape}")

print(A+B)
print(A-B)
print(A*B)
print(A/B)

dot_product = np.dot(A, B)
print(f"Dot product of A and B: {dot_product}")

# Reshape A into 5x1 matrix
A_reshaped = A.reshape(5, 1)
print(f"Array A reshaped to 5x1 matrix:")
print(A_reshaped)
print(f"New shape: {A_reshaped.shape}")



import pandas as pd

data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'Age': [20, 22, 19, 21, 20],
    'Grade': ['A', 'B', 'A', 'C', 'B'],
    'Marks': [85, 78, 92, 65, 74]
}


students_data = pd.DataFrame(data)
print("Students DataFrame created:")
print(students_data)
print(f"\nDataFrame shape: {students_data.shape}")
print(f"DataFrame columns: {list(students_data.columns)}")

print("\n Accessing Data:")

print("First 3 rows of the DataFrame:")
first_three_rows = students_data.head(3)
print(first_three_rows)

print("\n" + "-" * 30)

print("Name and Marks columns only:")
name_marks = students_data[['Name', 'Marks']]
print(name_marks)

print("\n" + "-" * 30)

print("Students with grade 'A':")
grade_A_students = students_data[students_data['Grade'] == 'A']
print(grade_A_students)