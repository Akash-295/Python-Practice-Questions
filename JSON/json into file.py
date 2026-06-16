
#Save JSON into a file using dump().

import json

user={
    'name': 'Avni',
    'age':20,
    'hair':'green'
}

with open ('file.json', 'w') as file:
    json.dump(user, file, indent=3)
    