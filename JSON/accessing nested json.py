
#Access nested keys

import json 

student = {
    "name":"boji",
    "age": 21,
    "skills":{
        "language":"python",
        "level": "advance"
    },
}

print(student["skills"]["language"])