queue = {
    "name" : "orders.in",
    "consumers" : 2,
    "depth" : 4200,
    "max_depth" : 5000
}

depth = queue["depth"]
max_depth = queue["max_depth"]
consumers = queue["consumers"]
limit = depth / max_depth * 100

if consumers == 0 and depth > 0:
    print(f"Alert: No consumers, consumers: {consumers}")
elif limit >= 80:
    print(f"Alert: Queue threshold reached. Depth :{depth}")
else:
    print(f"Everything is good. Depth : {depth}")
