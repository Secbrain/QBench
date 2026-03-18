import json
from buggy import normalize_vector

vec = [3.0, 4.0]
result = normalize_vector(vec)
print(json.dumps({"value": [round(x, 1) for x in result]}))
