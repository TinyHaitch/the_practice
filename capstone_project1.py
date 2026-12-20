records = [
    ["Ada", 72, "math"],
    ["Bayo", 85, "physics"],
    ["Chidi", 88, "math"],
    ["Dami", 45, "chemistry"],
    ["Emeka", 91, "physics"],
    ["Funke", 38, "math"],
    ["Gbenga", 88, "chemistry"],
    ["Halima", 67, "physics"],
]
# Print the top student's name and score, and the bottom student's name and score
heighest_student = records[0][1]
lowest_student = records[0][1]

heighest_student_name = records[0][0]
lowest_student_name = records[0][0]
for record in records:
    if record[1] >= heighest_student:
        heighest_student = record[1]
        heighest_student_name = record[0]

    if record[1] <= lowest_student:
        lowest_student = record[1]
        lowest_student_name = record[0]

for record in records:
    if record[1] == lowest_student:
        print(record[0])

for record in records:
    if record[1] > 80:
        print(f"{record[0]} has the score {record[1]} from {record[2]} ")

for record in records:
    if record[2] == "physics":
        print(f"{record[0]} is offering {record[2]}")

for record in records:
    if record[0] == "Dami":
        print(record[1])
print(heighest_student)
print(lowest_student)


# Student that passes
print("=" * 20)
print("Print the Student that passes")
print("=" * 20)
pass_counter = 0
fail_counter = 0
for record in records:
    if record[1] >= 50:
        pass_counter += 1
    elif record[1] < 50:
        fail_counter += 1
if fail_counter == 0:
    print("All Student passes")

print(pass_counter, fail_counter)

print("=" * 20)
print("% pass")
print("=" * 20)

total_student = pass_counter + fail_counter
percentage_pass = (pass_counter / total_student) * 100
percentage_fail = (fail_counter / total_student) * 100


print(f"the total % of student that pass is {percentage_pass}")
print(f"the total % of student that failed is {percentage_fail}")

# Print first student that failed
position = 0
for record in records:
    if record[1] < 50:
        print(record[0], "is the first student that failed at position", position)
        break
    position += 1
else:
    print("No student failed")

# did every math student pass?
for record in records:
    if record[2] == "math" and record[1] < 50:
        print("Not all student pass", "first student to fail is", record[0])
        break
else:
    print("All math students passed")

# 5. Print the average score for math students only.
student_grade = 0
math_total = 0
for record in records:
    if record[2] == "math":
        student_grade += record[1]
        math_total += 1

if math_total > 0:
    print("Math average:", student_grade / math_total)
