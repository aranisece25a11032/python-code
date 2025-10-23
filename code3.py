import pandas as pd
import numpy as np

data = {'player': ['virat', 'rohit', 'shubhman', 'virat','axar','nitish']}
df = pd.DataFrame(data)

players = df['player'].to_list()

df2 = pd.DataFrame()

for cricket in players:
    df2[cricket] = np.where(df['player'] == cricket, 1, 0)

df3 = pd.concat([df, df2], axis=1)

print("encoded data:")
print(df3)