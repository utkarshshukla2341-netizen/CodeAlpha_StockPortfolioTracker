# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 400,
    "AMZN": 190
}

portfolio = {}
total_investment = 0

print("================================")
print("      STOCK PORTFOLIO TRACKER")
print("================================")

print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

# Take user input
num_stocks = int(input("\nHow many different stocks do you want to buy? "))

for i in range(num_stocks):
    stock_name = input("\nEnter stock symbol: ").upper()

    if stock_name in stock_prices:
        quantity = int(input("Enter quantity: "))

        if quantity > 0:
            portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity
        else:
            print("Quantity must be positive.")
    else:
        print("Stock not available!")

# Calculate total investment
print("\n========== YOUR PORTFOLIO ==========")

for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    investment = price * quantity
    total_investment += investment

    print(f"{stock}: {quantity} shares x ${price} = ${investment}")

print("-----------------------------------")
print(f"Total Investment Value: ${total_investment}")

# Save portfolio in a text file
with open("portfolio.txt", "w") as file:
    file.write("STOCK PORTFOLIO REPORT\n")
    file.write("======================\n")

    for stock, quantity in portfolio.items():
        price = stock_prices[stock]
        investment = price * quantity

        file.write(
            f"{stock}: {quantity} shares x ${price} = ${investment}\n"
        )

    file.write(f"\nTotal Investment: ${total_investment}")

print("\nPortfolio saved successfully in portfolio.txt")