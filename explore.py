#####################################################
# Reflections
#
#1. It checks if certain conditions are true 
#
#2. The first reutrns data, and the second returns a dataframe. The second is more complicated and is used for harder series
#
#3. I would choose pandas because it is more simple
#####################################################

import pandas as pd

# EXERCISE 1: Load it
print("\n--- EXERCISE 1: Load it ---")

df = pd.read_csv('data/retail_sales.csv')

print(df.head())
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())
print("Data types:")
print(df.dtypes)


# EXERCISE 2: Filter by region
print("\n--- EXERCISE 2: Filter by region ---")

south = df[df['region'] == 'South']

print("South row count:", len(south))
print(south.head())


# EXERCISE 3: Top 5 by revenue
print("\n--- EXERCISE 3: Top 5 by revenue ---")

top_5 = df.sort_values('revenue', ascending=False).head(5)

print(top_5)


# EXERCISE 4: Two-condition filter
print("\n--- EXERCISE 4: Two-condition filter ---")

big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]

print("Big South row count:", len(big_south))
print(big_south.head())


# EXERCISE 5: A new column
print("\n--- EXERCISE 5: A new column ---")

df['per_unit'] = df['revenue'] / df['quantity']

print(df.head())
print("Mean per-unit price:", df['per_unit'].mean())


# EXERCISE 6: Unique values
print("\n--- EXERCISE 6: Unique values ---")

print("Unique regions:")
print(df['region'].unique())

print("Region counts:")
print(df['region'].value_counts())


# EXERCISE 7: Select columns
print("\n--- EXERCISE 7: Select columns ---")

selected = df[['region', 'product', 'revenue']]

print(selected.shape)
print(selected.head())


# EXERCISE 8: Save
print("\n--- EXERCISE 8: Save ---")

df.to_csv('data/explored.csv', index=False)

print("File saved successfully: data/explored.csv")
