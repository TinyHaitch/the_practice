scores = [55, 82, 47, 91, 68, 39, 77]


print("=" * 20)
print("Print the smallest score without min()")
print("=" * 20)
check_smallest = scores[0]
for score in scores:
    if score <= check_smallest:
        check_smallest = score

print(check_smallest)


print("=" * 20)
print("Count how many scores are 50 or more (a pass), and how many are below 50 (a fail). Print both counts once, after the loop")
print("=" * 20)
over_50 = 0
under_50 = 0
for score in scores:
    if score >= 50:
        over_50 += 1
    elif score < 50:
        under_50 += 1

print(over_50)
print(under_50)


print("=" * 20)
print("Find the first score below 50 and print its position in the list")
print("=" * 20)
position_counts = 0
for score in scores:
    position_counts += 1
    if score < 50:
        print(f"{score} is in position {position_counts} and its less than 50")
        break
else:
    print("no fails")


print("=" * 20)
print("Print the average score without sum() or len()")
print("=" * 20)

total_sum = 0
item_count = 0

for score in scores:
    item_count += 1
    total_sum += score

print(total_sum)
print(item_count)

average_score = total_sum / item_count
print(average_score)
