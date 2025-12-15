import numpy as np

try:
    data = [] #list to store student data
    with open("marks.txt", "r") as file: #open input file and reads data
        for line in file:
            reg, exam, cw = line.strip().split(",")
            exam = float(exam)
            cw = float(cw) #convert marks to float
            total = exam * 0.8 + cw * 0.2  #calculate the total marks (80% of exam thats written as 0.8, 20% of coursework written as 0.2)
#assign grade
            if total >= 85:
                grade = "A"
            elif total >= 70:
                grade = "B"
            elif total >= 55:
                grade = "C"
            else:
                grade = "F"   
            data.append((int(reg), exam, cw, total, grade)) #store data in list
    dtype = [ ("RegNo", int),("Exam", float),("CW", float),("Total", float),("Grade", "U1")]  #create structured numpy array
    students = np.array(data, dtype=dtype)
    students = np.sort(students, order="Total")[::-1]
    with open("results.txt", "w") as f: 
        for s in students:
            f.write(
                str(s["RegNo"]) + " " +
                str(round(s["Total"], 2)) + " " +
                s["Grade"] + "\n"
            ) #write results to output file
    print("Grade:")
    print("A Grade:", np.sum(students["Grade"] == "A"))
    print("B Grade:", np.sum(students["Grade"] == "B"))
    print("C Grade:", np.sum(students["Grade"] == "C"))
    print("F Grade:", np.sum(students["Grade"] == "F"))
    print("\n Results processed successfully!")
except:
    print("Error occurred! Please check the input file.")
