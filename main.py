from tiingo import TiingoClient
import pandas as pd

config = {
    'api_key': 'fe8a1b78003b017904bd399d96df24f2328a2ede',
}
client = TiingoClient(config)

# META
meta = client.get_dataframe(
    ticker='META',
    metric_name='adjClose',
    frequency='daily'
)

# BRK.B
brkb = client.get_dataframe(
    ticker='BRK.B',
    metric_name='adjClose',
    frequency='daily'
)

print(meta.tail())
print(brkb.tail())