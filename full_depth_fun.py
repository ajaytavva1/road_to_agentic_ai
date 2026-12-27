def full_depth(queues):
    problems = []
    for q in queues:
        depth = q["depth"]
        max_depth = q["max_depth"]
        name = q["name"]
        if((depth / max_depth * 100) >= 80):
            problems.append(name)
    return problems

queues = [
    {
        "name" : "ORDERS.IN",
        "depth" : 4000,
        "max_depth" : 5000
    },
    {
        "name" : "SEC_ORDERS.IN",
        "depth" : 200,
        "max_depth" : 5000
    }
]
result = full_depth(queues)
print(result)
