
#Convert JSON string into dictionary using loads().
import json

json_file = '{"name":"Avani", "age":20}'

dict_file = json.loads(json_file)
print("Json to Dictionsry file:", dict_file)
print(type(dict_file))