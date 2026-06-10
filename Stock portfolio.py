stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 420
}
portfolio = {}
total = 0
print("=== STOCK PORTFOLIO TRACKER ===")
while True:
    stock = input("Enter stock symbol (DONE to stop): ").upper()
    if stock == "DONE":
        break
    if stock not in stocks:
        print("Invalid stock")
        continue
    qty = int(input("Quantity: "))
    investment = stocks[stock] * qty
    portfolio[stock] = {
        "quantity": qty,
        "value": investment
    }
    total += investment
print("\nPortfolio Summary")
for stock, details in portfolio.items():
    print(stock, "-", details["quantity"], "shares")
print("Total Investment:", total)
profit_percent = 10
estimated_profit = total * profit_percent / 100
print("Estimated Profit:", estimated_profit)

with open("report.txt", "w") as file:
    file.write("Portfolio Report\n")
    file.write("====================\n")

    for stock, details in portfolio.items():
        file.write(f"{stock}: {details['quantity']} shares\n")

    file.write(f"\nTotal Investment: {total}")
    file.write(f"\nEstimated Profit: {estimated_profit}")

print("Report Saved Successfully!")