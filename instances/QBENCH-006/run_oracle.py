import json
from buggy import bell_counts

counts = bell_counts(500)
print(json.dumps({"distribution": counts}))
