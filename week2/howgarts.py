students = [
    {"name": "Hermione", "house": "Gryffindor", "patronus": "Otter"},
    {"name": "Harry", "house": "Gryffindor", "patronus": "Stag"},
    {"name": "Ron", "house": "Gryffindor", "patronus": "Jack Russel terrier"},
    {"name": "Hermione", "house": "Slytherin", "patronus": None},
]

for student in students:
    print(student["name"], student["house"], student["patronus"], sep=", ")



# v4
# students = {
#     "Hermione": "Gryffindor", 
#     "Harry": "Gryffindor", 
#     "Ron": "Gryffindor", 
#     "Draco": "Slytherin",
# }

# for student in students:
#     print(student, students[student], sep=", ")


# v3
#students = ["Hermione", "Harry", "Ron", "Draco"]
# for i in range(len(students)):
#     print(i + 1, students[i])


# v2
# for student in students:
#     print(student)


# v1
# print(students[0])
# print(students[1])
# print(students[2])