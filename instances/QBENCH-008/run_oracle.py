import json
from buggy import parity_counts

counts = parity_counts(400)
print(json.dumps({"distribution": counts}))
