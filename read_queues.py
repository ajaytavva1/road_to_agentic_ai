import json
from pathlib import Path

folder = Path(__file__).parent
path = folder / "queues.json"

with open(path) as file:
    queues = json.load(file)

for q in queues:
    name = q.get("name", "unknown")
    print(name, q["depth"])

'''[
    {
        "name":"orders.in",
        "depth":5000
    },
    {
        "name":"orders.out",
        "depth":500
    },
    {
        "depth":25
    }
] '''