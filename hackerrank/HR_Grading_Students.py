def gradingStudents(grades):
    ans = []
    for grade in grades:
        if grade >= 38 and grade % 5 >= 3:
            ans.append(grade + (5 - grade % 5))
        else:
            ans.append(grade)
    return ans