# Stock Portfolio Tracker

# Dictionary of stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420
}

portfolio = []
total_investment = 0

print("=" * 40)
print("      STOCK PORTFOLIO TRACKER")
print("=" * 40)

print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(f"{stock} : ${price}")

while True:

    stock_name = input("\nEnter Stock Name: ").upper()

    if stock_name in stock_prices:

        try:
            quantity = int(input("Enter Quantity: "))

            if quantity <= 0:
                print("Quantity must be greater than 0!")
                continue

        except ValueError:
            print("Please enter a valid number!")
            continue

        price = stock_prices[stock_name]
        investment = price * quantity
        total_investment += investment

        portfolio.append((stock_name, quantity, investment))

        print("Stock Added Successfully!")

    else:
        print("Stock Not Available!")

    choice = input("Do you want to add another stock? (yes/no): ").lower()

    if choice != "yes":
        break

print("\n" + "=" * 40)
print("        PORTFOLIO SUMMARY")
print("=" * 40)

for stock, quantity, investment in portfolio:
    print(f"{stock} - {quantity} shares = ${investment}")

print("-" * 40)
print(f"Total Investment = ${total_investment}")

# Save portfolio to a text file
with open("portfolio.txt", "w") as file:
    file.write("===== STOCK PORTFOLIO =====\n\n")

    for stock, quantity, investment in portfolio:
        file.write(f"{stock} - {quantity} shares = ${investment}\n")

    file.write("\n---------------------------------\n")
    file.write(f"Total Investment = ${total_investment}")

print("\nPortfolio saved successfully in portfolio.txt")