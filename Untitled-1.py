import pandas as pd
import numpy as np
from tkinter import messagebox as msg

df = pd.DataFrame({
    'city': ['osaka', 'osaka', 'osaka', 'osaka', 'tokyo', 'tokyo', 'tokyo'],
    'food': ['apple', 'orange', 'banana', 'banana', 'apple', 'apple', 'banana'],
    'price': [100, 200, 250, 300, 150, 200, 400],
    'quantity': [1, 2, 3, 4, 5, 6, 7]
})
df_mean = df.groupby(['city','food'],as_index = False).agg({'price':[np.mean,np.sum],'quantity':np.sum})
print(df_mean)