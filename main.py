from portfolio import PORTFOLIO
from stocks import STOCKS
from simulate import buy, sell


def main():
    TOTAL_DAYS = 1
    while(TOTAL_DAYS <= 30):
        print(f"DAY {TOTAL_DAYS}:")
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
                
                curr_val = PORTFOLIO["portfolio_value"]
                print("Current Portfolio Value: ", curr_val)
                
                price = STOCKS[buy_select]["price"]            
                shares = int(input("How many shares would you like to purchase: "))
                new_port_val = buy(curr_val, shares, buy_select, price)
                print("Updated portfolio value: ", new_port_val) 
                print(PORTFOLIO["holdings"])    
                print(PORTFOLIO["transaction"])  
            else:
                print("Stock not found!")

        # Sell a stock
        elif command == 2:
            print("SELL")
            stock_list = list(PORTFOLIO['holdings'].keys())
            sell_select = input(f"Which stock of yours would you like to sell {stock_list}: ")
            if sell_select in PORTFOLIO["holdings"]:
                print("Found it!") 
                
                curr_val = PORTFOLIO["portfolio_value"]
                print("Current Portfolio Value: ", curr_val)
                
                curr_shares = PORTFOLIO["holdings"][sell_select]["shares"]
                print("Current shares: ", curr_shares)
                
                curr_th = PORTFOLIO["holdings"][sell_select]["total_holding"]
                print("Current hold: ", curr_th)
                
                price = STOCKS[sell_select]["price"]   
                shares = int(input("How many shares would you like to sell: "))
                
                if shares <= curr_shares:
                    new_port_val = sell(initial_value, shares, sell_select, price)
                else:
                    print(f"You don't have {shares} shares. Pick less!")
                print(PORTFOLIO["portfolio_value"])
                print(PORTFOLIO["holdings"])
                print(PORTFOLIO["transaction"])
            else:
                print("Stock not in portfolio.")

        # Check portfolio
        elif command == 3:
            print()
            print("Your Portfolio:")
            print("Portfolio Value: ", PORTFOLIO["portfolio_value"])
            print()
            
            curr_stocks = list(PORTFOLIO["holdings"].keys())
            for stock in curr_stocks:
                shares = PORTFOLIO["holdings"][stock]["shares"]
                curr_th = PORTFOLIO["holdings"][stock]["total_holding"]
                print(f"Stock: {stock}, Shares: {shares}, Holding: {curr_th}")
            
            print()
            print("Transaction History:")
            transactions = PORTFOLIO["transaction"]
            print(transactions)

        # Check price history
        elif command == 4:
            print("Price history")

        # Go next day
        elif command == 5:
            print("Next day")
            TOTAL_DAYS += 1
            

        # Check statistics
        elif command == 6:
            print("Statistics")
            
        

if __name__ == "__main__":
    main()
