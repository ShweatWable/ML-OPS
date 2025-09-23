import pandas as pd
import os

data={'Name':['Tom', 'nick', 'krish', 'jack'],
      'Age':[20, 21, 19, 18],
      'City':['New York', 'Los Angeles', 'Chicago', 'Houston']}


df = pd.DataFrame(data)
new_row={'Name':'Sam', 'Age':22, 'City':'San Francisco'}
df.loc[len(df.index)] = new_row

new_row2={'Name':'Anna', 'Age':23, 'City':'Boston'}
df.loc[len(df.index)] = new_row2
data_dir="data"
os.makedirs(data_dir, exist_ok=True)
file_path=os.path.join(data_dir, "sample_data.csv")
df.to_csv(file_path, index=False)
print(f"DataFrame saved to {file_path}")