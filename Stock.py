# Step 1: Stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 135,
    "AMZN": 120,
    "MSFT": 310
}

# Step 2: Input portfolio
portfolio = {}

while True:
    stock = input("Enter stock symbol (or 'done' to finish): ").upper()
    if stock == 'DONE':
        break
    if stock not in stock_prices:
        print("❌ Stock not available.")
        continue
    try:
        qty = int(input(f"Enter quantity for {stock}: "))
        portfolio[stock] = portfolio.get(stock, 0) + qty
    except ValueError:
        print("⚠️ Invalid quantity.")

# Step 3: Calculate and display investment
total_investment = 0
print("\n📊 Your Stock Portfolio:")
print("{:<10} {:<10} {:<10}".format("Stock", "Qty", "Value"))

for stock, qty in portfolio.items():
    value = stock_prices[stock] * qty
    total_investment += value
    print("{:<10} {:<10} ${:<10}".format(stock, qty, value))

print(f"\n💰 Total Investment: ${total_investment}")

# Step 4: Save to CSV file
save = input("Save to file? (y/n): ").lower()
if save == 'y':
    with open("portfolio.csv", "w") as f:
        f.write("Stock,Quantity,Value\n")
        for stock, qty in portfolio.items():
            f.write(f"{stock},{qty},{stock_prices[stock] * qty}\n")
        f.write(f"Total Investment,,{total_investment}\n")
    print("✅ Saved to portfolio.csv")