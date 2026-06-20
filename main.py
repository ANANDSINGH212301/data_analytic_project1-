import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('data.csv')

# cleaning of the data first

# Data Cleaning 
df.columns = df.columns.str.strip().str.lower().str.replace(' ', "_")  # cleaning the columns of the data 
df = df.drop_duplicates()


#Numerical Data Cleaning
df['price'] = df['price'].astype(str).str.replace(',', '').astype(float)  # cleaning the price column and converting it to float
df['area'] = df['area'].astype(str).str.replace(',', '').astype(int)  # cleaning the area column and converting it to int
df['rate_per_sqft'] = df['rate_per_sqft'].astype(str).str.replace(',', '').astype(int)  # cleaning the rate_per_sqft column and converting it to int


# Categorical Data Cleaning
df['status'] = df['status'].str.strip().str.lower()  # cleaning the status column
df['rera_approval'] = df['rera_approval'].str.strip().str.lower().map({'approved by rera': True, 'not approved by rera': False})  # cleaning the rera_approval column and converting it to boolean
df['flat_type'] = df['flat_type'].str.strip().str.lower()  # cleaning the flat_type column

df = df.drop_duplicates()


# Questions to be answered from the data


# Q1 | which is the most expensive flat  in the dataset
costliest_flat = df.loc[df['price'].idxmax()]

print(f'The most expensive flat in the dataset is: {costliest_flat["bhk_count"]} with a price of {costliest_flat["price"]/10000000} crores and an area of {costliest_flat["society"]} socity, located in {costliest_flat["locality"]} ')


# Q2 |  which locality has the highest average price.
avg_price_by_locality = df.groupby('locality')['price'].mean().idxmax()
print(f'The locality with the highest average price is: {avg_price_by_locality}')


# Q3 |  which locality has the highest average price per sqft.
avg_price_per_sqft_by_locality = df.groupby('locality')['rate_per_sqft'].mean().idxmax()
print(f'The locality with the highest average price per sqft is: {avg_price_per_sqft_by_locality}')


# Q4 |  Do ready to move flats have a higher average price than under construction flats?
do_ready_to_move_avg_price = df[df['status'] == 'ready to move']['price'].mean()
do_under_construction_avg_price = df[df['status'] == 'under construction']['price'].mean()
print(True if do_ready_to_move_avg_price > do_under_construction_avg_price else False)


# Q5 |  Do flats with RERA approval have a higher average price than those without RERA approval?
do_rera_approved_avg_price = df[df['rera_approval'] == True]['price'].mean()
do_rera_not_approved_avg_price = df[df['rera_approval'] == False]['price'].mean()
print(True if do_rera_approved_avg_price > do_rera_not_approved_avg_price else False)


# Q6 |  how does area affect the price of flats? (scatter plot)
sns.scatterplot(data=df, x='area', y='price')
plt.show()


# Q7 |  which bhk configuration is the most expensive ?
most_expensive_bhk = df.groupby('bhk_count')['rate_per_sqft'].mean().idxmax()
print(f'The most expensive BHK configuration is: {most_expensive_bhk} BHK')


# Q8 |  which property type is the most expensive?
most_expensive_property_type = df.groupby('flat_type')['rate_per_sqft'].mean().idxmax()
print(f'The most expensive property type is: {most_expensive_property_type}')


# Q9 |  top 5  builders
most_expensive_builder = df.groupby('company_name')['rate_per_sqft'].mean().sort_values(ascending = False).head(5)
print(f'The top 5 most expensive builders are :')
for builder in most_expensive_builder.index:
    print(f'{builder}: {most_expensive_builder[builder]}')


# Q10 |  are larger homses more expensive per sqft ? (scarrter plot)
sns.scatterplot(data=df, x='area', y='rate_per_sqft')
plt.show()
