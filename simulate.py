"""
This is the orchestrator of daily movements of our trades. Each day, it needs to:
- Allow users to buy and sell the stocks today
- Increment day if users commands
- Keep track of what as bought or sold, add that to user's portfolio
- Keep track of stock prices and history

We first start with user having $10k and use the current prices listed on the stocks.py
file. If a user buys or sells, it updates their `portfolio_value` in portfolio.py file.
We also update their `holdings` and `transactions` values. 

We also need to store the initial stock price values in `history` in stocks.py. 

If a user selects next day, we increment day counter in our main.py most likely.
"""

def buy(portfolio_value, shares, stock, stock_price):
    purchase_amt = shares * stock_price
    total_value = portfolio_value - purchase_amt
    return total_value

def sell(portfolio_value, shares, stock, stock_price):
    purchase_amt = shares * stock_price
    total_value = portfolio_value + purchase_amt
    return total_value

def main():
    portfolio_value = 10000
    shares = 2
    stock_price = 235.88
    stock = "MAN"

    new_port_val = sell(portfolio_value, shares, stock, stock_price)
    print(new_port_val)

if __name__ == "__main__":
    main()
