import urllib.request
import pandas as pd
import os

os.makedirs('data', exist_ok=True)

url_data = 'https://archive.ics.uci.edu/ml/machine-learning-databases/adult/adult.data'
columns = ['age', 'workclass', 'fnlwgt', 'education', 'education-num', 'marital-status', 
           'occupation', 'relationship', 'race', 'sex', 'capital-gain', 'capital-loss', 
           'hours-per-week', 'native-country', 'income']

print("Downloading and formatting adult.csv...")
df = pd.read_csv(url_data, header=None, names=columns)
df.to_csv('data/adult.csv', index=False)
print("Done.")
