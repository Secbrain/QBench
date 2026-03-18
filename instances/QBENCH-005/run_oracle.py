import json
from buggy import expectation_z

value = round(expectation_z(), 3)
print(json.dumps({"value": value}))
