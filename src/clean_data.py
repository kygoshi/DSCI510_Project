import pandas as pd
import numpy as np
from datetime import datetime
import os

# Import visualization library
import matplotlib.pyplot as plt
import seaborn as sns

# Set Style
plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial', 'sans-serif']
plt.rcParams['axes.unicode_minus'] = False
sns.set_style("whitegrid")
sns.set_palette("husl")


input_dir = '../data/raw'
output_dir = '../data/processed'

filename = 'books_data.csv'
filepath = os.path.join(input_dir, filename)

df = pd.read_csv(filepath, encoding='utf-8')

df.shape

df.head()

df.isnull().sum()

# Remove leading and trailing spaces
df['title'] = df['title'].str.strip()
# Delete records with empty titles
df = df[df['title'].notna()]
df = df[df['title'] != '']

df.isnull().sum()

df.head()

df.info()

df.duplicated().sum()

df['description'].str.strip().isnull().sum()

df.head()



df.info()

df

# Generate File Name
csv_name = "books_data_cleaned.csv"
csv_path = os.path.join(output_dir, csv_name)

# Save as CSV file
df.to_csv(csv_path, index=False, encoding='utf-8')