from collections import Counter
test_dictionary = {'Codingal': 3, 'is': 2, 'best': 2, 'for': 2, 'Coding': 1}
print(test_dictionary)
value_counts = Counter(test_dictionary.values())
user_value =int(input("Enter which value's frequency you would like to check: "))
frequency = value_counts[user_value]
print(f"The frequency of {user_value} is: {frequency}")