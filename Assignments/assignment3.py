####################### Third Assignment #######################

studentsRecord = [
    ("Alice", 85, 92, 78),
    ("Bob", 75, 88, 90),
    ("Charlie", 92, 90, 85),
    ("Alice", 85, 92, 78),
]

studentsAverage = []  # Global variable

def calculate_average():
    global studentsAverage
    for i in range(len(studentsRecord)):
        average = (studentsRecord[i][1] + studentsRecord[i][2] + studentsRecord[i][3]) / 3
        studentsAverage.append((studentsRecord[i][0], round(average, 2)))

calculate_average()

excellentStudents = []
studentNames = []
uniqueStudents = []

for j in range(len(studentsAverage)):
    if studentsAverage[j][1] >= 85:
        excellentStudents.append(studentsAverage[j][0])
        print(f"{studentsAverage[j][0]} - Average: {studentsAverage[j][1]} - Excellent")
    elif studentsAverage[j][1] < 85:
        print(f"{studentsAverage[j][0]} - Average: {studentsAverage[j][1]} - Needs Improvement")
    
print(f"\nExcellent Students: {excellentStudents}")


for k in range(len(studentsRecord)):
    studentNames.append(studentsRecord[k][0])
    

uniqueStudents = set(studentNames)

print(f"\nUnique Students: {uniqueStudents}\n")