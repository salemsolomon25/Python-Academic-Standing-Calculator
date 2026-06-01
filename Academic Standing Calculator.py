name= input('enter your name:')
major= input('enter your major:')
c1_grade = input('enter the grade for subject1 (A, B, C, D, F): ')
c2_grade = input('enter the grade for subject2 (A, B, C, D, F): ')
c3_grade = input('enter the grade for subject3 (A, B, C, D, F): ')
if c1_grade == 'A':
    c1_qpts = 4.0
elif c1_grade == 'B':
    c1_qpts = 3.0
elif c1_grade == 'C':
    c1_qpts = 2.0
elif c1_grade == 'D':
    c1_qpts = 1.0
elif c2_grade == 'F':
    c1_qpts = 0.0
if c2_grade == 'A':
    c2_qpts = 4.0
elif c2_grade == 'B':
    c2_qpts = 3.0
elif c2_grade == 'C':
    c2_qpts = 2.0
elif c2_grade == 'D':
    c2_qpts = 1.0
elif c2_grade == 'F':
    c2_qpts = 0.0
if c3_grade == 'A':
    c3_qpts = 4.0
elif c3_grade == 'B':
    c3_qpts = 3.0
elif c3_grade == 'C':
    c3_qpts = 2.0
elif c3_grade == 'D':
    c3_qpts = 1.0
elif c3_grade == 'F':
    c3_qpts = 0.0
else:
    print("Invalid")
    exit()
CGPA = (c1_qpts * 3 + c2_qpts * 3 + c3_qpts * 4)/10
Academic_Standing = 0
if CGPA>= 2.00 and CGPA <=4.00:
    Academic_Standing = "Good"
elif CGPA>= 1.75 and CGPA <=1.99:
    Academic_Standing = "Warning"
elif CGPA>= 1.00 and CGPA <=1.74:
    Academic_Standing = "Probation"
elif CGPA>= 0.00 and CGPA <=0.99:
    Academic_Standing = "Suspension"


print("name: ", name.title())
print("major: ", major.upper())
print("CGPA:", CGPA)
print("Academic_Standing:", Academic_Standing)
input("\n\nHit Enter to end program")






