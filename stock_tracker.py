# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 300
}

total_investment = 0

print("📈 Stock Portfolio Tracker")

while True:
    stock_name = input("Enter stock name (or type 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name in stock_prices:
        try:
            quantity = int(input("Enter quantity: "))
            investment = stock_prices[stock_name] * quantity
            total_investment += investment
            print(f"{stock_name} added. Value = ${investment}")
        except:
            print("Please enter valid quantity!")
    else:
        print("Stock not available!")

print("\n💰 Total Investment Value: $", total_investment)