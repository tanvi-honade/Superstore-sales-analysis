# Superstore Sales Analysis
# Analyzing sales performance by category and region

import pandas as pd
import matplotlib.pyplot as plt

# Create dataset
data = {
    'Category': ['Furniture', 'Technology', 'Office Supplies', 'Technology', 
                 'Furniture', 'Office Supplies', 'Technology', 'Furniture',
                 'Office Supplies', 'Technology'],
    'Region': ['West', 'East', 'Central', 'West', 'East', 
               'West', 'Central', 'East', 'West', 'East'],
    'Sales': [250, 800, 150, 1200, 400, 90, 950, 320, 200, 750],
    'Profit': [30, 200, 40, 350, -20, 25, 280, 50, 60, 180],
    'Quantity': [3, 5, 8, 4, 2, 10, 6, 3, 7, 4]
}

df = pd.DataFrame(data)
print("Dataset loaded!")
print("Shape:", df.shape)
print(df.head())

# Sales Analysis
print("=== SALES OVERVIEW ===")
print("Total Sales:", df['Sales'].sum())
print("Total Profit:", df['Profit'].sum())
print("Average Sales:", round(df['Sales'].mean(), 2))
print("Best Category by Sales:")
print(df.groupby('Category')['Sales'].sum().sort_values(ascending=False))
print("Best Region by Sales:")
print(df.groupby('Region')['Sales'].sum().sort_values(ascending=False))

# Charts
fig, axes = plt.subplots(1, 3, figsize=(15, 5))
fig.suptitle('Superstore Sales Analysis', fontsize=16)

df.groupby('Category')['Sales'].sum().plot(kind='bar', ax=axes[0], color=['blue', 'orange', 'green'])
axes[0].set_title('Sales by Category')
axes[0].set_xlabel('Category')
axes[0].set_ylabel('Total Sales')

df.groupby('Region')['Sales'].sum().plot(kind='bar', ax=axes[1], color=['red', 'purple', 'brown'])
axes[1].set_title('Sales by Region')
axes[1].set_xlabel('Region')

df.groupby('Category')['Profit'].sum().plot(kind='bar', ax=axes[2], color=['blue', 'orange', 'green'])
axes[2].set_title('Profit by Category')
axes[2].set_xlabel('Category')

plt.tight_layout()
plt.show()

# Key Insights
print("=== KEY BUSINESS INSIGHTS ===")
print("1. Technology is the top selling category with sales of", df.groupby('Category')['Sales'].sum()['Technology'])
print("2. East region generates the highest sales:", df.groupby('Region')['Sales'].sum()['East'])
print("3. Total profit margin:", round(df['Profit'].sum()/df['Sales'].sum()*100, 1), "%")
print("4. Furniture has negative profit in some orders - needs review")
print("5. Office Supplies has lowest sales but consistent profit")
