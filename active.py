medicalcause =input("DO you have medical cause ? press Y or N:" )
if medicalcause=="y":
    print("your allowed to write exam")
elif medicalcause=="n":
    attendance=float(input("Enter your attendance percentage: " ))
    if attendance>75:
        print("You are allowed to wirte an exam")
    else:
        print("Not allowed to write exams")
else:
    print("Press Y or N")
