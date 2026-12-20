"""
Task 6 – Exam Grades Table:
Given a list of lists grades, where each inner list holds one student's exam grades, use a nested loop
(no sum or max functions) to print:
1. the average of each student with 2 decimals
2. the average of each exam (column) with 2 decimals
3. the number of the best student and that student's average

Expected output:
Student 1: 80.00
Student 2: 93.33
Student 3: 61.67
Exam 1: 75.00
Exam 2: 80.00
Exam 3: 80.00
Best student: 2 (93.33)
"""

def grade_table(grades):
    # TODO: write your solution here
    maks = 0
    indeks = 0
    for i in range(len(grades)):
        print(f"Student {i+1}: {sum(grades[i])/len(grades[i]):.2f}")
        if (sum(grades[i])/len(grades[i])) > maks:
            maks = sum(grades[i])/len(grades[i])
            indeks = i
    for i in range(len(grades[0])):
        toplam = 0
        for j in range(len(grades)):
            toplam+=grades[j][i]
        print(f"Exam {i+1}: {toplam/len(grades)}")
    
    print(f"Best students: {indeks+1} ({sum(grades[indeks])/len(grades[indeks]):.2f})")




grade_table([[70, 80, 90],
             [95, 85, 100],
             [60, 75, 50]])
