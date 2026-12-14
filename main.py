print("STUDENT GRADE CALCULATOR.")

Name=input("Enter your name:")
Marks=float(input("Enter your marks:"))

if Marks >= 80 and Marks <= 100:
    Grade="A"
elif Marks >= 70:
    Grade="B"
elif Marks >= 60:
    Grade="C"
elif Marks >= 50:
    Grade ="D"
elif Marks >= 0:
    Grade ="F"
else:
    Grade="Invalid Marks."

print(f"{Name},Your grade is:",Grade)
