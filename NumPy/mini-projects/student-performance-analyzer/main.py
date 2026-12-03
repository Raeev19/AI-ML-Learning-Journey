import numpy as np

students = np.array([
    [70, 80, 90],
    [60, 75, 85],
    [90, 95, 80],
    [50, 65, 70],
    [85, 90, 95]
])

weights = np.array([0.4, 0.3, 0.3])

names = np.array(["Aman", "Rahul", "Priya", "Rohit", "Sneha"])

#Avg marks of each student
Avg_marks= np.mean(students, axis=1)
print("Average marks of each student:", Avg_marks)

#Avg mraks of each subject
Subject_avg = np.mean(students, axis=0)
print("Average marks of each subject:", Subject_avg)

#Highest average marks among students
Highest_avg = np.argmax(Avg_marks)
print("Topper:", names[Highest_avg])
print("Highest average:", Avg_marks[Highest_avg])

#Lowest average marks among students
Lowest_avg = np.argmin(Avg_marks)
print("Lowest scorer:", names[Lowest_avg])
print("Lowest average:", Avg_marks[Lowest_avg])

#Highest marks in each subject
Highest_marks = np.max(students, axis=0)
print("Highest marks in each subject:", Highest_marks)

#Second highest marks in each subject
Second_highest_marks = np.partition(students, -2, axis=0)[-2]
print("Second highest marks in each subject:", Second_highest_marks)

#Lowest marks in each subject
Lowest_marks = np.min(students, axis=0)
print("Lowest marks in each subject:", Lowest_marks)

#Those students who scored above average in all subjects
Above_avg_students = names[np.all(students > Subject_avg, axis=1)]
print("Students who scored above average in all subjects:", Above_avg_students)

#Perentage of each student
Percentage = (np.sum(students, axis=1) / (students.shape[1] * 100)) * 100
print("Percentage of each student:", Percentage)

#Normalization 
Normalization=(students - np.min(students)) / (np.max(students) - np.min(students))
print("Normalized marks of each student:\n", Normalization)

#Weights of each student
Weighted_scores = np.dot(students, weights)
print("Weighted scores of each student:", Weighted_scores)

#Overall class average
class_avg = np.mean(students)
print("Overall class average:", class_avg)

#Index of Highest marks in each subject
Highest_marks_index = np.argmax(students, axis=0)
print("Index of highest marks in each subject:", Highest_marks_index)

#Count how many students scored above 80 in each subject
Above_80_count = np.sum(students > 80, axis=0)
print("Number of students who scored above 80 in each subject:", Above_80_count)

#Sorting students based on their average marks
sorted_indices = np.argsort(Avg_marks)[::-1]
sorted_names = names[sorted_indices]
print("Students sorted based on their average marks:", sorted_names)

#Students whose weighted score is above 80
Above_80_weighted = names[Weighted_scores > 80]
print("Students whose weighted score is above 80:", Above_80_weighted)

#Standard deviation of marks in each subject
std_dev_subjects = np.std(students, axis=0)
print("Standard deviation of marks in each subject:", std_dev_subjects)

#Top 2 students based on weighted scores
top_2_indices = np.argsort(Weighted_scores)[-2:][::-1]
top_2_students = names[top_2_indices]
print("Top 2 students based on weighted scores:", top_2_students)
