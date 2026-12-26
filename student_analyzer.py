# def analyze_students(students):

#     student_averages = {}
#     highest_avg = None
#     topper = None
#     above_80 = []

#     if not students:
#         return {
#         "student_averages": {},
#         "topper": None,
#         "highest_average": None,
#         "above_80": []
#     }


#     for st in students:
#         name = st["name"]
#         marks = st["marks"]

#         total = sum(marks.values())

#         avg = total / len(marks) if len(marks) > 0 else None

#         student_averages[name] = avg

#         if avg is not None and (highest_avg is None or avg > highest_avg):
#             highest_avg = avg
#             topper = name

#         if avg is not None and avg > 80:
#             above_80.append(name)

#     analysis = {
#         "student_averages": student_averages,
#         "topper": topper,
#         "highest_average": highest_avg,
#         "above_80": above_80
#     }

#     return analysis



# students = [
#     {
#         "name": "Rahul",
#         "marks": {
#             "math": 85,
#             "physics": 90,
#             "python": 95
#         }
#     },
#     {
#         "name": "Priya",
#         "marks": {
#             "math": 78,
#             "physics": 88,
#             "python": 92
#         }
#     }
# ]

# result = analyze_students(students)

# print(result)


def get_passed_students(students):
    passed = []

    for st in students:
        name = st["name"]
        marks = st["marks"]

        total = sum(marks.values())

        avg = total / len(marks) if len(marks) > 0 else None

        if avg is not None and avg >= 40:
            passed.append(name)


    return passed



students = [
    {"name": "Rahul", "marks": {"math": 80, "python": 90}},
    {"name": "Priya", "marks": {"math": 30, "python": 35}},
    {"name": "Aman", "marks": {}},
    {"name": "Neha", "marks": {"math": 40, "python": 40}}
]

result = get_passed_students(students)
print(result)
