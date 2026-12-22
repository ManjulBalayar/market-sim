from portfolio import PORTFOLIO
from stocks import EVENTS, STOCKS
from simulate import buy, change_price, change_volatility, sell
import random

def main():
    TOTAL_DAYS = 1
    idx = 0
    while TOTAL_DAYS <= 30:
        print(f"\nDay {TOTAL_DAYS} / 30")
        print("-" * 63)
        print("1 Buy   2 Sell   3 Portfolio   4 History   5 Next day   6 Stats")
        print("-" * 63)

        event = random.choice(EVENTS)
        event_name = event["name"]
        affected_stocks = event["affected_stocks"]
        return_adjustment = event["return_adjustment"]

        print(f"Event: {event_name} ({', '.join(affected_stocks)})")
        print()

        for key, data in STOCKS.items():
            print(f"{key:<4} {data['history'][idx]:>8.2f}")

        print(f"\nCash: {PORTFOLIO['portfolio_value']:.2f}")

        try:
            command = int(input("\nCommand: "))
        except ValueError:
            print("Enter a number from 1 to 6.")
            continue

        if command == 1:
            buy_select = input("Stock: ").strip().upper()
            if buy_select not in STOCKS:
                print("Stock not found.")
                continue

            price = STOCKS[buy_select]["history"][idx]
            try:
                shares = int(input("Shares: "))
                buy(PORTFOLIO["portfolio_value"], shares, buy_select, price)
            except ValueError as error:
                print(error)
                continue

            print(f"Bought {shares} {buy_select} at {price:.2f}. Cash: {PORTFOLIO['portfolio_value']:.2f}")

        elif command == 2:
            stock_list = list(PORTFOLIO["holdings"].keys())
            if not stock_list:
                print("No holdings to sell.")
                continue

            sell_select = input(f"Stock {stock_list}: ").strip().upper()
            if sell_select not in PORTFOLIO["holdings"]:
                print("Stock not in portfolio.")
                continue

            price = STOCKS[sell_select]["history"][idx]
            owned = PORTFOLIO["holdings"][sell_select]["shares"]
            print(f"You own {owned} shares.")
            try:
                shares = int(input("Shares: "))
                sell(PORTFOLIO["portfolio_value"], shares, sell_select, price)
            except ValueError as error:
                print(error)
                continue

            print(f"Sold {shares} {sell_select} at {price:.2f}. Cash: {PORTFOLIO['portfolio_value']:.2f}")

        elif command == 3:
            print(f"\nCash: {PORTFOLIO['portfolio_value']:.2f}")
            if not PORTFOLIO["holdings"]:
                print("No holdings.")
            else:
                for stock, holding in PORTFOLIO["holdings"].items():
                    print(f"{stock:<4} {holding['shares']} shares   {holding['total_holding']:.2f}")

            print("Transactions:", PORTFOLIO["transaction"] or "none")

        elif command == 4:
            print("Price history")

        elif command == 5:
            for key, data in STOCKS.items():
                r = change_volatility(data["volatility"], return_adjustment, key, affected_stocks)
                old_price = data["history"][idx]
                new_price = change_price(r, old_price)
                data["history"].append(new_price)

            TOTAL_DAYS += 1
            idx += 1

        elif command == 6:
            print("Statistics")

        else:
            print("Enter a number from 1 to 6.")

if __name__ == "__main__":
    main()
