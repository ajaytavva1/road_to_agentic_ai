import json
from pathlib import Path

def read_order(orders):
    Good = 0
    Bad = 0
    required = ["order_id","customer","amount"]
    
    for order in orders:
        missing_list = []
        count = 0
        for field in required:
            if field not in order or order[field] == "":
                missing_list.append(field)
                count = count + 1
        if(count > 0):
            Bad = Bad + 1
        else:
            Good = Good + 1     
        print(order.get("order_id", "unknown"), missing_list)
    print(f"Good: {Good}, Bad: {Bad}")


folder = Path(__file__).parent
path = folder / "orders.json"

with open(path) as file:
    orders = json.load(file)

read_order(orders)

'''
[
  {
    "order_id": "A1",
    "customer": "Ravi",
    "amount": 500
  },
  {
    "order_id": "A2",
    "amount": 900
  },
  {
    "order_id": "A3",
    "customer": "",
    "amount": 0
  },
  {
    "customer": "Meena"
  }
]
'''
