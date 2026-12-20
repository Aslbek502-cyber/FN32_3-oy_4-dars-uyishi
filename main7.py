def student_result(name, grades):
    a = sum(grades) / len(grades)
    return name, a


print(student_result("Ali", [5, 4, 5, 3, 5]))