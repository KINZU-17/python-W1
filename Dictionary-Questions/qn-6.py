def extract_subject_values(dict_list, subject):
    values = [d[subject] for d in dict_list if subject in d]
    print(values)

# Test cases
grades = [{'Math': 90, 'Science': 92}, {'Math': 89, 'Science': 94}, {'Math': 92, 'Science': 88}]

extract_subject_values(grades, 'Science')
extract_subject_values(grades, 'Math')