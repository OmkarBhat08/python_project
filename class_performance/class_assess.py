#! /usr/bin/python3
"""
2.Write a Python script that analyzes a text file containing student grades and generates a comprehensive report. (7 marks)
Input CSV Format:
csv
StudentID,Name,Math,Physics,Chemistry,Biology
S001,Alice Johnson,85,90,88,92
S002,Bob Smith,78,82,75,80
S003,Carol White,92,88,95,90
S004,David Brown,70,68,72,75
Requirements:
•	Read the CSV file
•	Create a class Student to store each student's information
•	Calculate individual student averages
•	Generate a report showing:
•	Total number of students
•	Class average for each subject
•	Overall class average
•	Top 3 students by overall average
•	Students who scored above 90 in any subject
•	Subject-wise highest and lowest scores
•	Handle file not found exceptions
•	Write formatted output to a text file
"""
import csv
input_file = "grades.csv"
output_file = "performance.txt"

students = []
class student:
    def __init__(self, StudentID, Name, Math, Physics, Chemistry, Biology):
        self.StudentID = StudentID
        self.Name = Name
        self.Math = Math
        self.Physics = Physics
        self.Chemistry = Chemistry
        self.Biology = Biology
        self.average = float((Math+Physics+Chemistry+Biology)/4)
        if((self.Math > 90) or (self.Physics > 90) or(self.Chemistry > 90) or(self.Biology > 90)):
            self.above90 = 1
        else:
            self.above90 = 0


def read_from_csv():
    try:
        with open(input_file, "r") as f:
            data = csv.DictReader(f)
            for row in data:
                studentx = student(row['StudentID'], row['Name'], int(row['Math']), int(row['Physics']), int(row['Chemistry']), int(row['Biology']))
                students.append(studentx)

    except FileNotFoundError:
        print("Error: The file ", input_file, " was not found.")

def gen_report():
    total_students = len(students)

    class_Math_min_avg_max = [100 , 0, 0]
    class_Physics_min_avg_max = [100 , 0, 0]
    class_Chemistry_min_avg_max = [100 , 0, 0]
    class_Biology_min_avg_max = [100 , 0, 0]
    for i in students:
        # Math
        if(i.Math < class_Math_min_avg_max[0]):
            class_Math_min_avg_max[0] = i.Math
        class_Math_min_avg_max[1] += i.Math
        if(i.Math > class_Math_min_avg_max[2]):
            class_Math_min_avg_max[2] = i.Math

        # Physics
        if(i.Physics < class_Physics_min_avg_max[0]):
            class_Physics_min_avg_max[0] = i.Physics
        class_Physics_min_avg_max[1] += i.Physics
        if(i.Physics > class_Physics_min_avg_max[2]):
            class_Physics_min_avg_max[2] = i.Physics

        # Chemistry
        if(i.Chemistry < class_Chemistry_min_avg_max[0]):
            class_Chemistry_min_avg_max[0] = i.Chemistry
        class_Chemistry_min_avg_max[1] += i.Chemistry
        if(i.Chemistry > class_Chemistry_min_avg_max[2]):
            class_Chemistry_min_avg_max[2] = i.Chemistry

        # Biology
        if(i.Biology < class_Biology_min_avg_max[0]):
            class_Biology_min_avg_max[0] = i.Biology
        class_Biology_min_avg_max[1] += i.Biology
        if(i.Biology > class_Biology_min_avg_max[2]):
            class_Biology_min_avg_max[2] = i.Biology

    class_Math_min_avg_max[1] = float(class_Math_min_avg_max[1]/total_students)
    class_Physics_min_avg_max[1] = float(class_Physics_min_avg_max[1]/total_students)
    class_Chemistry_min_avg_max[1] = float(class_Chemistry_min_avg_max[1]/total_students)
    class_Biology_min_avg_max[1] = float(class_Biology_min_avg_max[1]/total_students)

    overall_class_avg = 0
    for i in students:
        overall_class_avg += i.average
    overall_class_avg = float(overall_class_avg/total_students)

## Incomplete
    top_3_students = sorted(students, key=lambda x: x.average, reverse=True)[:3]
    top_3 = []
    for i in top_3_students:
        top_3.append(i.Name)

    above_90 = []
    for i in students:
        if(i.above90):
            above_90.append(i.Name)
    
    with open(output_file, "w") as f:
        f.write("========== STUDENT PERFORMANCE REPORT ==========\n")
        f.write(f"Total Number of Students: {total_students}\n")
        f.write(f"Overall class average: {overall_class_avg}\n")
        f.write("****** Subject Wise Analysis ******\n")
        f.write("Math:\n")
        f.write(f"Min: {class_Math_min_avg_max[0]}\n")
        f.write(f"Avg: {class_Math_min_avg_max[1]}\n")
        f.write(f"Max: {class_Math_min_avg_max[2]}\n")
        f.write("----------------------\n")
        f.write("Physics:\n")
        f.write(f"Min: {class_Physics_min_avg_max[0]}\n")
        f.write(f"Avg: {class_Physics_min_avg_max[1]}\n")
        f.write(f"Max: {class_Physics_min_avg_max[2]}\n")
        f.write("----------------------\n")
        f.write("Chemistry:\n")
        f.write(f"Min: {class_Chemistry_min_avg_max[0]}\n")
        f.write(f"Avg: {class_Chemistry_min_avg_max[1]}\n")
        f.write(f"Max: {class_Chemistry_min_avg_max[2]}\n")
        f.write("----------------------\n")
        f.write("Biology:\n")
        f.write(f"Min: {class_Biology_min_avg_max[0]}\n")
        f.write(f"Avg: {class_Biology_min_avg_max[1]}\n")
        f.write(f"Max: {class_Biology_min_avg_max[2]}\n")
        f.write("----------------------\n")
        f.write("****** TOP 3 Students by Average ******\n")
        f.write(f"{top_3}\n")
        f.write("****** Students who scored above 90 in any subject  ******\n")
        f.write(f"{above_90}\n")

read_from_csv()
gen_report()
