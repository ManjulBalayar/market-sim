STOCKS = {
    # Construction
    'YKM': {
        "price": 30.0,
        "volatility": 0.0278,
        "volatility_list": [0.0278],
        "history": [30.0],
        "event_history": []
    }, 
    # Tech Insurance
    'FRA': {
        "price": 22.11,
        "volatility": 0.0456,
        "volatility_list": [0.0456],
        "history": [22.11],
        "event_history": []
    }, 
    # FinTech
    'MAN': {
        "price": 45.76,
        "volatility": 0.0312,
        "volatility_list": [0.0312],
        "history": [45.76],
        "event_history": []
    }, 
    # Defense
    'JUK': {
        "price": 66.31,
        "volatility": 0.0281,
        "volatility_list": [0.0281],
        "history": [66.31],
        "event_history": []
    }
}

EVENTS = [
    {
        "name": "AI breakthrough",
        "affected_stocks": ["MAN", "FRA"],
        "return_adjustment": 0.08
    },
    {
        "name": "Cyberattack",
        "affected_stocks": ["JUK", "FRA"],
        "return_adjustment": -0.07
    },
    {
        "name": "Infrastructure bill passed",
        "affected_stocks": ["YKM"],
        "return_adjustment": 0.09
    },
    {
        "name": "Construction material shortage",
        "affected_stocks": ["YKM"],
        "return_adjustment": -0.06
    },
    {
        "name": "Defense contract awarded",
        "affected_stocks": ["JUK"],
        "return_adjustment": 0.10
    },
    {
        "name": "Peace treaty signed",
        "affected_stocks": ["JUK"],
        "return_adjustment": -0.08
    },
    {
        "name": "FinTech regulation crackdown",
        "affected_stocks": ["MAN"],
        "return_adjustment": -0.09
    },
    {
        "name": "Digital payments surge",
        "affected_stocks": ["MAN"],
        "return_adjustment": 0.06
    },
    {
        "name": "Natural disaster claims spike",
        "affected_stocks": ["FRA", "YKM"],
        "return_adjustment": -0.07
    },
    {
        "name": "Insurance premium increase",
        "affected_stocks": ["FRA"],
        "return_adjustment": 0.05
    },
    {
        "name": "Interest rate hike",
        "affected_stocks": ["MAN", "YKM"],
        "return_adjustment": -0.05
    },
    {
        "name": "Housing boom",
        "affected_stocks": ["YKM", "FRA"],
        "return_adjustment": 0.06
    },
    {
        "name": "Geopolitical tension",
        "affected_stocks": ["JUK"],
        "return_adjustment": 0.07
    },
    {
        "name": "Payment platform outage",
        "affected_stocks": ["MAN", "FRA"],
        "return_adjustment": -0.04
    },
    {
        "name": "Major data breach",
        "affected_stocks": ["FRA", "MAN"],
        "return_adjustment": -0.08
    }
]

