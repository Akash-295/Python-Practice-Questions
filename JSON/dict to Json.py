
#Convert a dictionary into JSON using dumps().

import json

user={
    'name': 'Avni',
    'age':20
}

json_file = json.dumps(user)
print(json_file)
print(type(json_file))