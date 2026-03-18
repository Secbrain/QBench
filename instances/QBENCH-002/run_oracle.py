import json
from buggy import basis_state_index

value = basis_state_index("101")
print(json.dumps({"value": value}))
