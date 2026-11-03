import math
print(math.pi)

import array as ar

arr = ar.array('i', [1, 2, 3, 4, 5])
print(arr)

import os

print(os.getcwd())

#high leveel operation 


import json

data = {
    "name": "John",
    "age": 30
}

json_str = json.dumps(data)
print(json_str)
