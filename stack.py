# Stock Tracker Project

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 330,
    "AMZN": 170
}

total_investment = 0
report = []

print("===== STOCK INVESTMENT TRACKER =====")

# Number of stocks to enter
num_stocks = int(input("How many stocks do you want to enter? "))

# Taking stock details from user
for i in range(num_stocks):
    print(f"\nStock {i + 1}")

    stock_name = input("Enter stock name: ").upper()
    quantity = int(input("Enter quantity: "))

    if stock_name in stock_prices:
        price = stock_prices[stock_name]
        investment = price * quantity
        total_investment += investment

        report.append(
            f"{stock_name} | Quantity: {quantity} | Price: ${price} | Value: ${investment}"
        )

        print(f"Added: {stock_name} - Investment Value = ${investment}")

    else:
        print("Stock not found in the price list!")

# Display summary
print("\n===== INVESTMENT SUMMARY =====")

for item in report:
    print(item)

print(f"\nTotal Investment Value = ${total_investment}")

# Save report to text file
with open("stock_report.txt", "w") as file:
    file.write("===== STOCK INVESTMENT REPORT =====\n\n")

    for item in report:
        file.write(item + "\n")

    file.write(f"\nTotal Investment Value = ${total_investment}")

print("\nReport saved successfully as 'stock_report.txt'")