import json
from buggy import estimate_expectation

value = round(estimate_expectation(), 3)
print(json.dumps({"value": value}))
