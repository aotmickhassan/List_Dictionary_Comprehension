# Dictionary Comprehension:
# Rule: {key:value for item in iterable if condition} /
# - key: expression for dictionary key
# - value: expression for dictionary value
# - item: variable representing each element in iterable
# - iterable: sequence to iterate over (list, tuple, string, etc.)
# - if condition: optional filter (can be omitted)
#     new_dict = {new_key: new_value for (key,value) in dictionary.items() if condition}

import random
names = ["Alex", "Beth", "Caroline", "Dave", "Eleanor", "Freddie"]
student_scores = {student: random.randint(1, 100) for student in names}
print(student_scores)
for student in student_scores:
    print(f"Student: {student}")
    print(f"{student}\'s Score: {student_scores[student]}")
    # print(f"Student\'s Score: {student_scores[student]}")
passed_score = {student: student_scores[student] for student in student_scores if student_scores[student] > 60}
print(passed_score)

student_score = {
    "alex": 58,
    "Beth": 48,
    "Caroline": 33,
    "Dave": 63,
    "Eleanor": 32,
    "Freddie": 78
}
passed_student={student:score for (student,score) in student_score.items() if score>=50}
print(passed_student)

# Dictionary Comprehension 1:
sentence = "What is the Airspeed Velocity of an Unladen Swallow?"
list_word=sentence.split()
print(list_word)
result ={word: len(word) for word in list_word}
print(result)

# Dictionary Comprehension 2:
weather_c = {"Monday": 12, "Tuesday": 14, "Wednesday": 15, "Thursday": 14, "Friday": 21, "Saturday": 22, "Sunday": 24}
weather_f = {day: (temp * 9 / 5) + 32 for (day, temp) in weather_c.items()}
print(weather_f)


# =====================================================================================================================================
# List Comprehension:
# Rule: [expression/new_item for item in iterable/list if condition]
# - expression: operation to perform on each item
# - item: variable representing each element in iterable
# - iterable: sequence to iterate over (list, tuple, etc.)
# - if condition: optional filter (can be omitted)

numbers = [1, 2, 3]
new_list = []
for n in numbers:
    add_1 = n + 1
    new_list.append(add_1)
print(new_list)

new_list = [n + 1 for n in numbers]
print(f"List Comprehension: {new_list}")

# Squaring Numbers
numbers = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
squared_numbers = [number ** 2 for number in numbers]
print(squared_numbers)

# Filtering Even Numbers:
list_of_strings = ['9', '0', '32', '8', '2', '8', '64', '29', '42', '99']
numbers = [int(number) for number in list_of_strings]
# print(numbers)
result = [number for number in numbers if number % 2 == 0]
print(result)

# Data Overlap
with open("file1.txt") as file1:
    list1 = file1.readlines()

with open("file2.txt") as file2:
    list2 = file2.readlines()

result = [int(num) for num in list1 if num in list2]
print(result)


# Pandas DataFrame:
student_dict = {
    "student": ["Michael", "Sarah", "David"],
    "score": [92, 78, 95 ]
}
# Looping through:
# for (key,value) in student_dict.items():
#     print(key)
#     print(value)

import pandas

student_data_frame = pandas.DataFrame(student_dict)
print(f"Student DataFrame:\n{student_data_frame}")

# for (key,value) in student_data_frame.items():
#     print(f"Column name: {key}")
#     print(f"{key}\'s Values: \n{value}")

for (index, row) in student_data_frame.iterrows():
    print(f"Index: {index}")
    print(f"{index}\'s Row Data: {row}")
    print(f"{index}\'s Student's Row: {row.student}")
    print(f"{row.student}\'s Score: {row.score}")
    if row.student == "Sarah":
        print(row.score)
