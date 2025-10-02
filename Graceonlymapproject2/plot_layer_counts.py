import pandas as pd

df = pd.read_csv('GRACE-WATERS-POINTS 2.csv', header=None, names=['id','x','y','z','label'])
print(df['label'].value_counts().head(20))
