def insert_spaces(word):
    result = ""
    for char in word:
        if char.isupper() and result != "":
            result += " "
        result += char
    print(result)

# Test cases
insert_spaces("PythonExercises")
insert_spaces("PythonExercisesPracticeSolution")