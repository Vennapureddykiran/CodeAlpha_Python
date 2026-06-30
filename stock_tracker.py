prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330
}

total = 0

print("Available Stocks:", list(prices.keys()))

while True:
    stock = input("Enter stock name (or 'done'): ").upper()

    if stock == "DONE":
        break

    if stock in prices:
        qty = int(input("Enter quantity: "))
        total += prices[stock] * qty
    else:
        print("Stock not available")

print("Total Investment Value = $", total)