def check_order(order):
    mis_list = []
    if "order_id" not in order or order["order_id"] == "" :
        mis_list.append("order_id")
    if "customer" not in order or order["customer"] == "": 
        mis_list.append("customer")
    if "amount" not in order or order["amount"] == "":
        mis_list.append("amount")
    return mis_list

a = {
    "order_id": "A1",
    "customer": "Ravi",
    "amount": 500,
}
result = check_order(a)
print("Result of A", result)
b = {"order_id": "A2", "amount": 900}
result = check_order(b)
print("Result of B", result)
c = {
    "order_id": "A3",
    "customer": "",
    "amount": 0,
}
result = check_order(c)
print("Result of C", result)
d = {}
result = check_order(d)
print("Result of D", result)

