files = [
    "data.csv",
    "data1.pdf",
    "new_data.csv",
    "new_data.csv",
    "report2.txt",
    "report1.txt",
]

for file in files:
    if not file.endswith(".csv"):
        print(f"{file} is not a csv file")

    else:
        print("All data is in csv")


for file in files:
    if file == file:
        print(f"{file} is a duplicate file")

    else:
        print("No duplicate file found")
