# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320
}

print("Welcome to Stock Portfolio Tracker")
print("Available stocks:", ", ".join(stock_prices.keys()))

total_value = 0
portfolio = []

while True:
    stock_name = input("\nEnter stock name (or type 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Invalid stock name")
        continue

    quantity = int(input(f"Enter quantity of {stock_name}: "))

    price = stock_prices[stock_name]
    investment = price * quantity

    total_value += investment
    portfolio.append(f"{stock_name},{quantity},{investment}")

    print(f"{stock_name} added. Investment value: {investment}")

print("\nTotal Investment Value:", total_value)

save = input("Do you want to save the result? (yes/no): ").lower()

if save == "yes":
    with open("portfolio.txt", "w", encoding="utf-8") as file:
        file.write("Stock,Quantity,Investment\n")
        for item in portfolio:
            file.write(item + "\n")
        file.write("\nTotal Investment: " + str(total_value))

    print("Portfolio saved in portfolio.txt")

print("Thank you for using the Stock Portfolio Tracker")
