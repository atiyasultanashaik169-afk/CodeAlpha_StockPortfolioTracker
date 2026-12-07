stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 150
}

portfolio = {}

print("Welcome to Stock Portfolio Tracker!")
print("Available stocks:", list(stock_prices.keys()))

while True:
    print("\n1. Add Stock")
    print("2. View Portfolio")
    print("3. Exit")
    choice = input("Enter your choice (1/2/3): ")

    if choice == "1":
        symbol = input("Enter stock symbol (AAPL/TSLA/GOOGL/MSFT/AMZN): ").upper()
        if symbol in stock_prices:
            qty = int(input(f"Enter quantity for {symbol}: "))
            portfolio[symbol] = portfolio.get(symbol, 0) + qty
            print(f"Added {qty} shares of {symbol}")
        else:
            print("Stock not found!")

    elif choice == "2":
        print("\n--- Your Portfolio ---")
        total = 0
        for symbol, qty in portfolio.items():
            value = qty * stock_prices[symbol]
            total += value
            print(f"{symbol}: {qty} shares x ${stock_prices[symbol]} = ${value}")
        print(f"Total Portfolio Value: ${total}")

    elif choice == "3":
        print("Thank you! Exiting...")
        break
    else:
        print("Invalid choice!")