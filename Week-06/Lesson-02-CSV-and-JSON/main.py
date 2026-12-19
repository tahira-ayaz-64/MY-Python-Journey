import csv

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Name", "Age", "Course"])
    writer.writerow(["Sara", 20, "Python"])
    writer.writerow(["Ali", 21, "HTML"])
    writer.writerow(["Ayesha", 19, "JavaScript"])

print("CSV file created successfully!")

import csv

with open("students.csv", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)


    import csv

with open("students.csv", "a", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Hina", 22, "PHP"])

print("New student added successfully!")