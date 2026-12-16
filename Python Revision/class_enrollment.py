python_students = {"S01", "S02", "S03", "S05", "S08", "S09"}
dbms_students = {"S02", "S04", "S05", "S06", "S09", "S10"}
all_students = {"S01", "S02", "S03", "S04", "S05",
                "S06", "S07", "S08", "S09", "S10"}

both = python_students & dbms_students

exactly_one = python_students ^ dbms_students

python_only = python_students - dbms_students

neither = all_students - (python_students | dbms_students)

print("(a) Both courses:", sorted(both))
print("(b) Exactly one course:", sorted(exactly_one))
print("(c) Python only:", sorted(python_only))
print("(d) Neither course:", sorted(neither))

print("\n----- ENROLMENT REPORT -----")

for student in sorted(all_students):
    courses = []

    if student in python_students:
        courses.append("Python")

    if student in dbms_students:
        courses.append("DBMS")

    if courses:
        print(f"{student} : {', '.join(courses)}")
    else:
        print(f"{student} : No courses")