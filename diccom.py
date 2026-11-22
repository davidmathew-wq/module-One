items = ["pencil","eraser"]
stock_counts = [12, 0]
inventory = {item: count for item, count in zip(items, stock_counts)}
print (inventory)