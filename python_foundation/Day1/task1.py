# University Student Performance Management System

list_stud = [
    {
        "Student_ID": 101,
        "Student_name": "areeba",
        "Age": 19,
        "Department": "computer Science",
        "marks": {
            "subj1": 20,
            "subj2": 70,
            "subj3": 50
        }
    },
    {
        "Student_ID": 102,
        "Student_name": "noor",
        "Age": 20,
        "Department": "computer engineering",
        "marks": {
            "subj1": 23,
            "subj2": 79,
            "subj3": 40
        }
    }
]


def add_stud(Student_ID, Student_name, Age, Department, m1, m2, m3):
    list_stud.append({
        "Student_ID": Student_ID,
        "Student_name": Student_name,
        "Age": Age,
        "Department": Department,
        "marks": {
            "subj1": m1,
            "subj2": m2,
            "subj3": m3
        }


    })


print("-----WELCOME TO OUR UNIVERSITY-------")
print("current Student Details Available:")
print(list_stud);
add_stud(103, "ayesha", 23, "pharmacy", 20, 45, 34)
print("Updated Student Details Available:")
print(list_stud);





