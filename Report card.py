# -*- coding: utf-8 -*-
"""
Created on Thu Aug 28 20:21:29 2025

@author: DELL USER
"""
Name = input("Enter Student Name: ")
Rollno = input("Enter Roll No: ")
Subjects = ["Maths", "Science", "English", "Computer", "Social Studies"]
Marks = []

for subject in Subjects:
    score = int(input(f"Enter marks for {subject}: "))
    Marks.append(score)
total = sum(Marks)
percentage = total / len(Marks)

if percentage >= 90:
    grade = "A+"
elif percentage >= 75:
    grade = "A"
elif percentage >= 60:
    grade = "B"
elif percentage >= 50:
    grade = "C"
else:
    grade = "Fail"

print("\n Report Card")
print(f"Name: {Name}")
print(f"Roll No: {Rollno}")
for i in range(len(Subjects)):
    print(f"{Subjects[i]}: {Marks[i]}")
print(f"Total Marks: {total}")
print(f"Percentage: {percentage:.2f}%")
print(f"Grade: {grade}")
print("\n Congratulations")

