"""
Filename: data cleaner.py
Author: <Laudat, Noah>
Created: <16/12/2026>
Instructor: Burgess
"""

raw_data = [42, "3.14", True, "error", 100, False, "25", 9.81, "N/A", 0]

#Booleans: [True, False]
#Numbers: [42.0, 100.0, 9.81, 0.0]
#Strings: ['3.14', 'error', '25', 'N/A']

Booleans = []
Numbers = []
Strings = []

for i in range(len (raw_data)):

    if isinstance(raw_data[i], bool):
        Booleans.append(raw_data[i])
    elif isinstance(raw_data[i], int):
        Numbers.append(float(raw_data[i]))
    elif isinstance(raw_data[i], str):
        Strings.append(raw_data[i])
    elif isinstance(raw_data[i], float):
        Numbers.append(raw_data[i])

print(Booleans)
print(Numbers)
print(Strings)





