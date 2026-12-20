"""
Task 11 – Student Records:
Given a list of dictionaries students, where each student has the keys name, department and gpa, print:
1. the name of every honour student (gpa at least 3.0), in the given order
2. the name of the student with the highest gpa
3. the average gpa of each department with 2 decimals, with the departments in alphabetical order
Hint: for part 3, build a dictionary that maps each department to a list of gpa values.

Expected output:
Honour: Ada
Honour: Can
Top student: Ada
Civil: 2.75
Software: 3.25
"""

def student_report(students):
    # TODO: write your solution here
    pass


students = [
    {"name": "Ada", "department": "Software", "gpa": 3.6},
    {"name": "Mert", "department": "Civil", "gpa": 2.4},
    {"name": "Ece", "department": "Software", "gpa": 2.9},
    {"name": "Can", "department": "Civil", "gpa": 3.1},
]
student_report(students)
