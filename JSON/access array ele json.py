
#Access array elements inside JSON.

import json 
#Json string 

student = """{           
    "name":"boji",
    "age": 21,
    "skills":[
        "python",
        "sql",
        "Gen AI"
    ]     
}"""

file = json.loads(student)  #json to python data
print("File after converting json to dict:",file)
print(type(file))
print(file["skills"])