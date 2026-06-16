
#Read JSON file using load().

import json

with open('file.json', 'r') as file:
    data=json.load(file)
    print(data)
    print(type(data))