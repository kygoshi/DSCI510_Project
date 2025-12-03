# Import visualization library
import matplotlib.pyplot as plt
import seaborn as sns

# Set Style
plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial', 'sans-serif']
plt.rcParams['axes.unicode_minus'] = False
sns.set_style("whitegrid")
sns.set_palette("husl")
import pandas as pd
import numpy as np
from datetime import datetime
import os
input_dir = '../data/processed'

filename = 'books_data_cleaned.csv'
filepath = os.path.join(input_dir, filename)

df = pd.read_csv(filepath, encoding='utf-8')
df

# Price statistics
print(f"Average price: £{df['price'].mean():.2f}")
print(f"Median price: £{df['price'].median():.2f}")
print(f"Highest price: £{df['price'].max():.2f}")
print(f"Lowest price: £{df['price'].min():.2f}")


# Create derived fields for visualization
df['price_range'] = pd.cut(df['price'],
                           bins=[0, 20, 30, 40, 50, 100],
                           labels=['£0-20', '£20-30', '£30-40', '£40-50', '£50+'])

df['stock_level'] = pd.cut(df['stock_quantity'],
                            bins=[0, 10, 20, 100],
                            labels=['Low Stock', 'Medium Stock', 'High Stock'])


# Price histogram
plt.figure(figsize=(10, 6))
plt.hist(df['price'], bins=30, edgecolor='black', alpha=0.7, color='skyblue')
plt.axvline(df['price'].mean(), color='red', linestyle='--',
            label=f'Mean: £{df["price"].mean():.2f}')
plt.axvline(df['price'].median(), color='green', linestyle='--',
            label=f'Median: £{df["price"].median():.2f}')
plt.xlabel('Price (£)', fontsize=12)
plt.ylabel('Frequency', fontsize=12)
plt.title('Price Histogram', fontsize=14, fontweight='bold')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# Price range distribution
plt.figure(figsize=(10, 6))
price_range_counts = df['price_range'].value_counts().sort_index()
colors = ['#3498db', '#2ecc71', '#f39c12', '#e74c3c', '#9b59b6']
bars = plt.bar(range(len(price_range_counts)), price_range_counts.values, color=colors, edgecolor='black')
plt.xticks(range(len(price_range_counts)), price_range_counts.index, rotation=45)
plt.xlabel('Price Range', fontsize=12)
plt.ylabel('Number of Books', fontsize=12)
plt.title('Books Distribution by Price Range', fontsize=14, fontweight='bold')
plt.grid(True, alpha=0.3, axis='y')
for i, val in enumerate(price_range_counts.values):
    plt.text(i, val + 0.5, str(val), ha='center', fontsize=10)
plt.tight_layout()
plt.show()

# Rating distribution bar chart
plt.figure(figsize=(10, 6))
rating_counts = df['rating'].value_counts().sort_index()
colors_rating = ['#e74c3c', '#e67e22', '#f39c12', '#3498db', '#2ecc71']

# Rating Pie Chart
plt.figure(figsize=(10, 8))
rating_counts = df['rating'].value_counts().sort_index()
colors_rating = ['#e74c3c', '#e67e22', '#f39c12', '#3498db', '#2ecc71']
plt.pie(rating_counts.values, labels=[f'{int(r)} Stars' for r in rating_counts.index],
        autopct='%1.1f%%', startangle=90, colors=colors_rating)
plt.title('Rating Distribution (Percentage)', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.show()


# Price vs. Rating Dispersion Chart
plt.figure(figsize=(10, 6))
scatter = plt.scatter(df['price'], df['rating'],
                     alpha=0.6, s=100, c=df['rating'],
                     cmap='RdYlGn', edgecolors='black', linewidth=0.5)
plt.xlabel('Price (£)', fontsize=12)
plt.ylabel('Rating (Stars)', fontsize=12)
plt.title('Price vs Rating', fontsize=14, fontweight='bold')
plt.grid(True, alpha=0.3)
plt.colorbar(scatter, label='Rating')
z = np.polyfit(df['price'], df['rating'], 1)
p = np.poly1d(z)
plt.plot(df['price'], p(df['price']),
        "r--", alpha=0.8, linewidth=2, label='Trend Line')
plt.legend()
plt.tight_layout()
plt.show()

top_categories = df['category'].value_counts().head(10)

# Pie Chart of Classification Distribution
plt.figure(figsize=(12, 8))
top_10_categories = df['category'].value_counts().head(10)
others_count = len(df) - top_10_categories.sum()
labels = list(top_10_categories.index) + ['Others']
sizes = list(top_10_categories.values) + [others_count]
plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90)
plt.title('Category Distribution (Top 10 + Others)', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.show()