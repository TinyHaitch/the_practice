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

# second-highest score and name in one loop
student_with_best_score_name = ""
student_with_best_score = 0
runner_up_student_name = ""
runner_up_student_score = 0
for record in records:
    # lets initiate name and score
    name = record[0]
    score = record[1]
    # here we've set the name and score
    if record[2] == "math" and score > student_with_best_score:
        # the starting score is 0 for the first pass
        runner_up_student_score = student_with_best_score
        runner_up_student_name = student_with_best_score_name

        student_with_best_score = score
        student_with_best_score_name = name

    elif record[2] == "math" and score > runner_up_student_score:
        # so here it didnt meet the best student and we are checking if it meets the current runner up
        runner_up_student_score = score
        runner_up_student_name = name

print(runner_up_student_name, "is the runner up with", runner_up_student_score)

'''
Exercise 7: find the student with the longest name.

You may use len() for this one. Counting letters by hand needs a loop inside a loop, which we haven't covered yet.
Gbenga and Halima both have 6 letters. Print the first one found: Gbenga.
Then change one character in your if so it prints Halima instead.
'''
longest_name = records[0][0]
for record in records:
    if len(record[0]) > len(longest_name):
        longest_name = record[0]

print(longest_name, "is the longest name")

longest_name = ""
longest_count = 0

for record in records:
    name = record[0]

    count_letter = 0
    for letter in name:
        count_letter += 1

    if count_letter > longest_count:
        longest_count = count_letter
        longest_name = name
print(longest_name)


best_score = 0
best_name = ""

for record in records:
    if record[1] > best_score:
        best_score = record[1]
        best_name = record[0]

print(best_name, best_score)

# CLASS REPORT
print("##" * 20)
print(f"{"*"*13} CLASS REPORT {"*"*13}")
print("##" * 20)

heighest_student = records[0][1]
lowest_student = records[0][1]

heighest_student_name = records[0][0]
lowest_student_name = records[0][0]

student_that_pass = 0
student_that_failed = 0

position = 0

first_fail_name = ""
first_fail_position = 0

for record in records:

    if record[1] >= heighest_student:
        heighest_student = record[1]
        heighest_student_name = record[0]

    if record[1] <= lowest_student:
        lowest_student = record[1]
        lowest_student_name = record[0]

    if record[1] >= 50:
        student_that_pass += 1
    elif record[1] < 50:
        student_that_failed += 1

    if record[1] < 50 and first_fail_name == "":
        first_fail_name = record[0]
        first_fail_position = position

    position += 1


if fail_counter == 0:
    print("All Student passes")

if first_fail_name == "":
    print("All students passed")
else:
    print(
        f'First to fail: {first_fail_name} at position {first_fail_position}')


total_student = student_that_pass + student_that_failed
student_percentage_pass = (student_that_pass / total_student) * 100

print(f'Top student:{heighest_student_name} {heighest_student}')
print(f'Lowest student:{lowest_student_name} {lowest_student}')
print(f'Passed: {student_that_pass}')
print(f'Failed: {student_that_failed}')
print(student_percentage_pass)
