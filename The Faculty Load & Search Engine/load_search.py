import pandas as pd

class Course:
    def __init__(self, course_code, name, Type, credit, semester):
        self.course_code = course_code
        self.name = name
        self.type = Type
        self.credit = credit
        self.semester = semester
        self.teacher = set()
    
df = pd.read_csv('The Faculty Load & Search Engine/CprE_Subject .csv')

courses = {}
for index , row in df.iterrows():
    code = row["CourseCode"]
    teacher = row["Lecturer"]
    credit = int(row["Credit"].split("(")[0])
    
    if code not in courses:
        course = Course(
            row["CourseCode"],
            row["Name"],
            row["Type"],
            credit,
            row["Semester"]
        )
        course.teacher.add(teacher)
        courses[code] = course
    else:
        courses[code].teacher.add(teacher)

def find_course(code):
    if code in courses:
        course = courses[code]
        return  f"Name: {course.name} \nCredits: {course.credit} \nLecturers: {','.join(course.teacher)}"
    return "Course Not Found"

def report_load():
    load = {}
    
    for course in courses.values():
        for teacher in course.teacher:
            if teacher not in load:
                load[teacher] = 0
            load[teacher] += course.credit
    
    for teacher,credit in load.items():
        print (f"Lecturer: {teacher} | Total Load: {credit} Credits")
        
  
print(find_course(10123108))
report_load()

