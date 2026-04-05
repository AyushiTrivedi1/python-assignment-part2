student_name = "Ayesha Sharma"
subjects     = ["Math", "Physics", "CS", "English", "Chemistry"]
marks        = [88, 72, 95, 60, 78]

for i in range(len(subjects)):
    score = marks[i]
    
    if 90 <= score <= 100:
        grade = "A+"
    elif 80 <= score <= 89:
        grade = "A"
    elif 70 <= score <= 79:
        grade = "B"
    elif 60 <= score <= 69:
        grade = "C"
    else:
        grade = "F"
    
    print(subjects[i], "-", score, "-", grade)


# Total marks
total = sum(marks)

# Average marks
average = total / len(marks)

# Highest scoring subject
max_marks = max(marks)
max_index = marks.index(max_marks)
top_subject = subjects[max_index]

# Lowest scoring subject
min_marks = min(marks)
min_index = marks.index(min_marks)
low_subject = subjects[min_index]

# Print results
print("Total Marks:", total)
print("Average Marks:", round(average, 2))
print("Highest Scoring Subject:", top_subject, "-", max_marks)
print("Lowest Scoring Subject:", low_subject, "-", min_marks)


#Using a while loop, simulate a marks-entry system that allows adding new subjects:
new_subjects_count = 0

while True:
    subject = input("Enter subject name (or type 'done' to finish): ")
    
    if subject.lower() == "done":
        break
    
    mark_input = input(f"Enter marks for {subject} (0–100): ")
    
    # Validate input
    try:
        score = float(mark_input)
        
        if 0 <= score <= 100:
            subjects.append(subject)
            marks.append(score)
            new_subjects_count += 1
        else:
            print("Marks must be between 0 and 100. Try again.")
    
    except ValueError:
        print("Invalid input! Please enter a numeric value.")

# After loop
total = sum(marks)
average = total / len(marks)

print("\nNew subjects added:", new_subjects_count)
print("Updated average:", round(average, 2))