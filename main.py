grocery_queue = ["apple", "milk", "bread", "honey", "rice"]
print("Items in queue:", grocery_queue)

while grocery_queue:
    current_item = grocery_queue.pop(0)
    print(f"Billing: {current_item}")

print("Queue is empty. All items billed!")