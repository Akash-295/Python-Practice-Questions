
#Create nested JSON containing student information

import json

student = {
    "name":"boji",
    "age": 21,
    "skills":{
        "language":"python",
        "level": "advance"
    },
}

json_student=json.dumps(student, indent=4) #nested json 
print("Json Student: ", json_student)
print(type(json_student))

print(json_student[2])
