import pandas as pd
import numpy as np
data={
    "player" : ["virat", "rohit", "dhoni", "sachin", "rahul", "kl", "dravid", "head"],
    "runs" : [85, np.nan, 78, 90, 88, 76, np.nan, 89],
}
df=pd.DataFrame(data)
mean_marks=df["runs"].mean()
df["runs"].fillna(mean_marks, inplace=True)
print(df)



