grades = {"Alice":88, "Bob":74, "Charlie": 95, "Diana": 62, "Ethan":81}

total = 0
for score in grades.values():
    total += score

average = total / len(grades)
print(f"Class Average: {average:.2f}")

top_student = max(grades, key=grades.get)
bottom_student = min(grades, key=grades.get)

print(f"Top Scorer: {top_student} ({grades[top_student]})")
print(f"Bottom Scorer: {bottom_student} ({grades[bottom_student]})")

search_name = input("\nEnter a student's name to look up their grade: ")
result = grades.get(search_name, "Student not found in the grade book.")
print(f"{search_name}: {result}")
