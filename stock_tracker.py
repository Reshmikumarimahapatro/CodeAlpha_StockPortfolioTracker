
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

print("Welcome to Stock Portfolio Tracker!")

portfolio_total = 0
portfolio = []

while True:
    stock_name = input("\nEnter stock name (or 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not available!")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

        total = stock_prices[stock_name] * quantity
        portfolio_total += total

        portfolio.append(
            f"{stock_name} - Quantity: {quantity} - Value: {total}"
        )

        print("Stock Price:", stock_prices[stock_name])
        print("Investment Value:", total)

    except ValueError:
        print("Please enter a valid number.")

print("\n----- Portfolio Summary -----")

for item in portfolio:
    print(item)

print("Total Investment:", portfolio_total)

with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio Summary\n")
    for item in portfolio:
        file.write(item + "\n")
    file.write(f"Total Investment: {portfolio_total}\n")

print("Portfolio saved successfully!")
print("Thank you for using Stock Portfolio Tracker!")
