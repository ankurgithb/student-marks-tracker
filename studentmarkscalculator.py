import numpy as np #type: ignore

number1 = input("Enter the marks of 1st Student with spaces: ")
marks1 = np.array(number1.split(), dtype = int)

number2 = input("Enter the marks of 2nd Student with spaces: ")
marks2 = np.array(number2.split(), dtype = int)

number3 = input("Enter the marks of 3rd Student with spaces: ")
marks3 = np.array(number3.split(), dtype = int)

number4 = input("Enter the marks of 4th Student with spaces: ")
marks4 = np.array(number4.split(), dtype = int)

number5 = input("Enter the marks of 5th Student with spaces: ")
marks5 = np.array(number5.split(), dtype = int)

scores = np.array([marks1,
                    marks2,
                    marks3,
                    marks4,
                    marks5])
print(scores)
print("Total Score = ",np.sum(scores))
print("Average Score = ",np.mean(scores))
print("Highest Score = ",np.max(scores))
print("subject wise average :- ")
total = np.array(np.mean(scores, axis = 0))
print("Subject 1 = ",total[0])
print("Subject 2 = ",total[1])
print("Subject 3 = ",total[2])


    # * total marks
    # * average marks
    # * highest scorer
    # * subject-wise average