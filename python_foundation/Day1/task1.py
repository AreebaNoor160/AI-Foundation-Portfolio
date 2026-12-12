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

def remove_stud(Student_ID, Student_name, Age, Department, m1, m2, m3):
    list_stud.remove({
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

def find_grade(marks):
    sum=0;
    for x in marks.values():
        sum+=x;
    if sum>150:
        print(" grade A");
    elif sum<150 and sum>100:
        print("grade B");
    else:
        print("grade F");

def calculate_total_marks(marks):
    sum=0
    for x in marks.values():
        sum+=x;
    return sum;

def find_topper(list):
    total = 0
    topper = list[0]
    for stud in list:


        num=calculate_total_marks(stud["marks"])
        if total<num:
            total=num;
            topper=stud["Student_name"];

    print("topper is: " , topper ," wins the exam with marks : " , total )





print("-----WELCOME TO OUR UNIVERSITY-------")
print("current Student Details Available:")
print(list_stud);
add_stud(103, "ayesha", 23, "pharmacy", 20, 45, 34)
print("Updated Student Details Available:")
print(list_stud);
remove_stud(103, "ayesha", 23, "pharmacy", 20, 45, 34)
print("Updated Student Details Available:")
print(list_stud);
find_grade(list_stud[0]["marks"]);
find_topper(list_stud)






