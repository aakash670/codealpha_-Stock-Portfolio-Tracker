stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "AMZN": 130,
    "MSFT": 320
}


total_investment = 0

file = open("portfolio.csv", "w")

file.write("Stock,Quantity,Price,Investment\n")

print("📈 Welcome to Stock Portfolio Tracker")

num_stocks = int(input("How many stocks do you want to add? "))

# Loop for user input
for i in range(num_stocks):

    print(f"\nStock {i + 1}")

    # User inputs
    stock_name = input("Enter stock symbol: ").upper()
    quantity = int(input("Enter quantity: "))

    # Check if stock exists
    if stock_name in stock_prices:

        # Get stock price
        price = stock_prices[stock_name]

        # Calculate investment
        investment = price * quantity

        # Add to total investment
        total_investment += investment

        # Display details
        print(f"Price of {stock_name} = ${price}")
        print(f"Investment Value = ${investment}")

        # Save data to CSV file
        file.write(f"{stock_name},{quantity},{price},{investment}\n")

    else:
        print("❌ Stock not found!")

# Write total investment in CSV
file.write(f"\nTotal Investment,,,$ {total_investment}")

# Close file
file.close()

print("\n=================================")
print(f"💰 Total Investment = ${total_investment}")
print("✅ Data saved in portfolio.csv")
print("=================================")