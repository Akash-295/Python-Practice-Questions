
#removig a empty strings from the list 

str = ['list', '', 'tuple', 'strings', 'array','']

new_str = [x for x in str if x!='']
print("New String after removing empty string: ", new_str)