import json
from buggy import measure_bit

counts = measure_bit(300)
print(json.dumps({"distribution": counts}))
