nums = [4, 7, 10, 3, 8]

for num in nums:
    if num > 5:
        print(num)
    else:
        print(f"not upto {num}")

print("=" * 8)

print("=" * 8)
smaller_than_5 = True
for num in nums:
    if num < 5:
        smaller_than_5 = False
        print("some number are less than 5")
        break
    else:
        print("All are greater than or equal to 5")
