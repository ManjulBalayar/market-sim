from turtle import st
from portfolio import PORTFOLIO
from stocks import EVENTS, STOCKS
from simulate import buy, change_price, change_volatility, day_return, sell
import random

def pick_event(day):
    event = random.choice(EVENTS)
    event_name = event["name"]
    affected_stocks = event["affected_stocks"]
    return_adjustment = event["return_adjustment"]

    for stock in affected_stocks:
        STOCKS[stock]["event_history"].append({"day": day, "event": event_name})

    return event_name, affected_stocks, return_adjustment

def main():
    TOTAL_DAYS = 1
    idx = 0
    event_name, affected_stocks, return_adjustment = pick_event(TOTAL_DAYS)
    while TOTAL_DAYS <= 30:
        print(f"\nDay {TOTAL_DAYS} / 30")
        print("-" * 63)
        print("1 Buy   2 Sell   3 Portfolio   4 History   5 Next day   6 Stats")
        print("-" * 63)

        print(f"Event: {event_name} ({', '.join(affected_stocks)})")
        print()

        for key, data in STOCKS.items():
            print(f"{key:<4} {data['history'][idx]:>8.2f}   vol {data['volatility_list'][idx]:.4f}")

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
            stock_list = list(STOCKS.keys())
            stock_option = input(f"Pick stock {stock_list} to see history: ").strip().upper()
            
            if stock_option not in stock_list:
                print("No such stock.")   
                continue
            
            prices = STOCKS[stock_option]["history"]
            volatility = STOCKS[stock_option]["volatility_list"]
            event_history = STOCKS[stock_option]["event_history"]

            print(f"\n{stock_option} history")
            print(f"{'Day':<5}{'Price':>8}{'Change':>10}{'Volatility':>12}  Event")
            print("-" * 63)

            for i in range(TOTAL_DAYS):
                day = i + 1
                price = prices[i]
                vol = volatility[i]

                if i == 0:
                    change = "   -"
                else:
                    pct = (price - prices[i - 1]) / prices[i - 1] * 100
                    change = f"{pct:+.2f}%"

                event_label = "none"
                for item in event_history:
                    if item["day"] == day:
                        event_label = item["event"]
                        break

                print(f"{day:<5}{price:>8.2f}{change:>10}{vol:>12.4f}  {event_label}")


        elif command == 5:
            for key, data in STOCKS.items():
                today_volatility = data["volatility_list"][idx]
                r = day_return(today_volatility, return_adjustment, key, affected_stocks)
                old_price = data["history"][idx]
                new_price = change_price(r, old_price)
                data["history"].append(new_price)

                new_volatility = change_volatility(today_volatility)
                data["volatility"] = new_volatility
                data["volatility_list"].append(new_volatility)

            TOTAL_DAYS += 1
            idx += 1
            event_name, affected_stocks, return_adjustment = pick_event(TOTAL_DAYS)

        elif command == 6:
            print("Statistics")

        else:
            print("Enter a number from 1 to 6.")

if __name__ == "__main__":
    main()
