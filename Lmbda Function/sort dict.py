
#sort a dictionary by age:

people = [{'name':'ravi', "age":32},
          {'name':'vijay', "age":23},
          {'name':'ravi', "age":11}]

people.sort(key=lambda person:person['age'])
print("Sorted List of dictionsry by age: ", people)