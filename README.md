# Terminal Market Simulator

A simple 30-day stock market simulator that runs in the terminal. You start with $10,000 and can buy or sell four stocks. Each day, prices move from volatility and a random market event.

## Run

```bash
python3 main.py
```

## Stocks

| Ticker | Sector        | Start price |
|--------|---------------|-------------|
| YKM    | Construction  | 30.00       |
| FRA    | Tech Insurance| 22.11       |
| MAN    | FinTech       | 45.76       |
| JUK    | Defense       | 66.31       |

## Commands

| Key | Action |
|-----|--------|
| 1   | Buy |
| 2   | Sell |
| 3   | Check portfolio |
| 4   | Check price history |
| 5   | Go to next day |

## Example

Start of day 1:

```text
Day 1 / 30
---------------------------------------------------------------
1 Buy   2 Sell   3 Portfolio   4 History   5 Next day   6 Stats
---------------------------------------------------------------
Event: Infrastructure bill passed (YKM)

YKM     30.00   vol 0.0278
FRA     22.11   vol 0.0456
MAN     45.76   vol 0.0312
JUK     66.31   vol 0.0281

Cash: 10000.00

Command: 1
Stock: MAN
Shares: 2
Bought 2 MAN at 45.76. Cash: 9908.48
```

Portfolio after the buy:

```text
Command: 3
Cash: 9908.48
MAN  2 shares   91.52
Transactions: [-91.52]
```

History after moving to day 2:

```text
Command: 4
Pick stock ['YKM', 'FRA', 'MAN', 'JUK'] to see history: MAN

MAN history
Day     Price    Change  Volatility  Event
---------------------------------------------------------------
1       45.76         -      0.0312  none
2       44.25    -3.29%      0.0306  none
```

A buy that costs more than available cash is rejected:

```text
Command: 1
Stock: MAN
Shares: 10000
Not enough cash for that purchase.
```

## How a day works

Each day has at most one event. The event stays the same until you press `5`.

On next day, each stock gets:

- a random return based on that day's volatility
- the event adjustment, if the stock is affected
- a small change to volatility for the following day
