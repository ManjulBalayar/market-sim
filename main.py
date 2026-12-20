from portfolio import PORTFOLIO
from stocks import STOCKS
from simulate import buy, sell

def main():
    
    print("="*150)
    print("Press 1 to BUY. Press 2 to SELL. Press 3 to check portfolio. Press 4 to check price history. Press 5 to go to next day. Press 6 to check statistics.")
    print("="*150)
    print()
    
    initial_value = PORTFOLIO["initial_cash"]
    print("Initial Portfolio Value: ", initial_value)
    
    
    for key, data in STOCKS.items():
        price = data["price"]
        volatility = data["volatility"]
        print(f"Stock: {key}, Price: {price}, Volatility: {volatility}")
    
    print()
    
    command = int(input("Enter your command: "))
    
    # Buy a stock
    if command == 1:
        print("BUY")
        buy_select = input("Which stock would you like to buy: ")
        if buy_select in STOCKS:
            print("Found it!") 
            price = STOCKS[buy_select]["price"]            
            shares = int(input("How many shares would you like to purchase: "))
            new_port_val = buy(initial_value, shares, buy_select, price)
            print("Updated portfolio value: ", new_port_val)       
        else:
            print("Stock not found!")

    # Sell a stock
    elif command == 2:
        print("SELL")
        sell_select = input(f"Which stock of yours would you like to sell {PORTFOLIO['holdings']}: ")
        if sell_select in STOCKS:
            print("Found it!") 
            price = STOCKS[sell_select]["price"]   
            shares = int(input("How many shares would you like to sell: "))
            new_port_val = sell(initial_value, shares, sell_select, price)
            print("Updated portfolio value: ", new_port_val) 

    # Check portfolio
    elif command == 3:
        print("Portfolio")

    # Check price history
    elif command == 4:
        print("Price history")

    # Go next day
    elif command == 5:
        print("Next day")

    # Check statistics
    elif command == 6:
        print("Statistics")

if __name__ == "__main__":
    main()
