from score_Analyzer_Function_Jurica import nameNumberAndLetter,letterGradeScore
amountOfGrades = int(input("How many grades are there?\n"))
for _ in range(amountOfGrades):
    name = input("Whats the student name?\n")
    grade = int(input("Whats the grade?\n"))
    letter = letterGradeScore(grade)
    print(nameNumberAndLetter(name, grade, letter))