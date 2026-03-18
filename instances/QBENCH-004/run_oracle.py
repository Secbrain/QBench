import json
from buggy import measure_two_qubit

counts = measure_two_qubit(300)
print(json.dumps({"distribution": counts}))
