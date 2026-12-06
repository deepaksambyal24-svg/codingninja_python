

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
from mysql.connector.utils import int8store
from sqlalchemy.ext.asyncio import result

from inspect_column import inspect_column


from show_problem_function import show_problem
import warnings
warnings.filterwarnings('ignore')


def separator():
    print("\n" * 5)
    print("*" * 80)
    print("\n")
plt.style.use('ggplot')
# pd.set_option('display.max_columns', 200)
show_problem(1,'ii')
df=pd.read_csv('superstore_data.csv')
# ##################################################################################################
#1) explore the first 5 rows of my data set
print(df.head(5))

show_problem(1,'iii')
# checking the data type
print(df.dtypes)
separator()



#################################################################
# SUMMARY
columns=df.columns
print(columns)
separator()
col=(['Sales Price', 'Quantity', 'Discount', 'Profit'])  # pasted required columns from out put
# because there are some numrical columns we don't require to analyze the summary of that  eg row id
print(df[col].describe().round(2)) # check statistics of only required columns
separator()
#####################
# the number of unique values in each columns
separator()
print(f'the number of unique values in each columns are as follows :')
print(df.nunique())
show_problem(1, "iv")

answer_1_iv = """
INCONSISTENCIES:
------------------------------------------------------------

1. Row ID is like an index number.

2. Date columns are of string type and need to be converted
   into appropriate date formats.

3. County and City should be transformed into codes for
   memory optimization.

4. Postal Code is currently int64. It should be downcast
   to a smaller integer datatype.

5. Region should be converted into categorical data type.

6. Sales Price can be rounded to 2 decimal places.
   Its datatype is currently float64.

7. Quantity column could be converted to int8.

8. Discount is currently float64 and could be downcast
   to a smaller floating-point datatype.

9. Profit could be converted to float32.

------------------------------------------------------------

REASON FOR OPTIMIZATION:

All these datatype conversions and downcasting operations
are intended for memory optimization.

When working with large datasets, reducing unnecessary
memory consumption can significantly improve efficiency.

------------------------------------------------------------

************** TO BE DONE IN LATER STEPS **************
"""

print(answer_1_iv)
separator()
# NULL VALUES IN EACH COLUMNS
print(f'the number of missing values in each columns are as follows :')
print(df.isna().sum())
#  NULL VALUES:----> In ship mode and quantity column there are 98 and 18 NA values Resp.
separator()
# 2) ----> HANDLING DUPLICATES

show_problem(2,"i")
duplicate_row=df.duplicated().sum()
affected_id=df.loc[df['Order ID'].duplicated(),'Order ID'].nunique()
print(f'Affected rows : {affected_id}')
#   HANDLING DUPLICATES
show_problem(2,"ii")
print(" problem no 2 HANDLING DUPLICATES ")
print('\n*5')
# BEFORE CLEANING
before_rows = len(df)
duplicate_rows = df.duplicated().sum()
affected_order_ids = df.loc[ df.duplicated(),'Order ID'].nunique()
print("BEFORE CLEANING")
print(f"Total rows: {before_rows}")
print(f"Duplicate rows: {duplicate_rows}")
print(f"Distinct Order IDs affected: {affected_order_ids}")
df = df.drop_duplicates()
df = df.drop(columns=['Row ID']).reset_index(drop=True)
after_rows = len(df)
after_duplicates = df.duplicated().sum()
print("\nAFTER CLEANING")
print(f"Total rows: {after_rows}")
print(f"Duplicate rows remaining: {after_duplicates}")
print("\nCLEANING SUMMARY")
print(f"Rows removed: {before_rows - after_rows}")
print(f"Distinct Order IDs affected: {affected_order_ids}")

#############################################################################################################
# 3) Normalize the order data and ship date
show_problem(3,"i")

df['Order Date'] = pd.to_datetime( df['Order Date'], format='%d/%m/%y')
ship_raw = df['Ship Date'].astype('string')

slash_mask = ship_raw.str.contains('/', na=False)
hyphen_mask = ship_raw.str.contains('-', na=False)
ship_date = pd.Series(pd.NaT,index=df.index,dtype='datetime64[ns]')
ship_date.loc[slash_mask] = pd.to_datetime(ship_raw.loc[slash_mask],format='%d/%m/%y')

ship_date.loc[hyphen_mask] = pd.to_datetime( ship_raw.loc[hyphen_mask], format='%Y-%m-%d')


df['Ship Date'] = ship_date

print(df[['Order Date', 'Ship Date']].dtypes)

print(df[['Order Date', 'Ship Date']].head(20))

# extract the year from the date coloumns

show_problem(3,'ii')
# extract year from order date column
df['order_date_year']=df['Order Date'].dt.year

# extract year from order id column
df['order_id_year']=df['Order ID'].str.extract(r'-(.*?)-').astype(int)

df_date_mismatch=df[df['order_date_year']!=df['order_id_year']][['Order ID','Order Date','order_date_year','order_id_year']]
print(df_date_mismatch.shape)

df['Order Date Original'] = df['Order Date'].copy()

mask = df['order_date_year'] != df['order_id_year']

df.loc[mask, 'Order Date'] = df.loc[mask].apply(    lambda row: row['Order Date'].replace(
        year=int(row['order_id_year'])),axis=1)

df['order_date_year'] = df['Order Date'].dt.year
remaining_mismatch = df[df['order_date_year'] != df['order_id_year']]

print("Remaining year mismatches:", len(remaining_mismatch))
print("""
ORDER DATE YEAR CORRECTION
============================================

The year extracted from Order ID was used as
the reference year for correcting Order Date.

The original month and day were preserved.

Original Order Date values have been retained
in a separate column for comparison.
i found 40 records in which date mismatching 
observed
All corrected records were revalidated for
chronological consistency.

NOTE:
This correction assumes that the year embedded
in Order ID is authoritative and requires
confirmation against the source data.

============================================
""")
remaining_invalid = df[df['Ship Date'] < df['Order Date']].copy()
print(remaining_invalid [['Order ID', 'Order Date', 'Ship Date']])
print(f"""
All 7 records had January Ship Dates with an incorrect year.
The Ship Date year was corrected from 2017 to 2018 after investigation.
Total records affected: 7
Unique Order IDs affected: {remaining_invalid['Order ID'].unique()}
Remaining discrepancies: {len(remaining_invalid)}
""")
df.loc[remaining_invalid.index, 'Ship Date'] += pd.DateOffset(years=1)



# rechecking any other discrempancies
remaining_invalid = df[
    df['Ship Date'] < df['Order Date']
].copy()

print("Remaining invalid records:", len(remaining_invalid))
separator()

show_problem(4,'i')
missing_ship = df.loc[df['Ship Mode'].isna()]
impute_ship = len(missing_ship)
affected_order_ids = missing_ship['Order ID'].unique()
print(f"Records affected: {impute_ship}")
print(f"Unique Order IDs affected: {affected_order_ids}")
impute_ship=df['Ship Mode'].isna().sum()

print(impute_ship)
separator()
impute_ship=df['Ship Mode'].isna().sum()
print(impute_ship)

df['Days to Ship'] = (df['Ship Date'] - df['Order Date']).dt.days
print(df[['Order Date', 'Ship Date', 'Days to Ship']].head(10))
separator()
print( f'checking the imputation for other values too ')
avg_shipping = df.groupby('Ship Mode')['Days to Ship'].median()

print(avg_shipping.round(2))

mask = df['Ship Mode'].isna()

choices = [
    'Same Day',
    'First Class',
    'Second Class',
    'Standard Class'
]
df.loc[mask, 'Ship Mode'] = np.select(
    [
        df.loc[mask, 'Days to Ship'] == 0,
        df.loc[mask, 'Days to Ship'].between(2, 3),
        df.loc[mask, 'Days to Ship'].between(4, 6),
        df.loc[mask, 'Days to Ship'] >= 7
    ],
    choices,
    default='Unknown'
)
show_problem(4,'ii')
print(f"Missing values after imputation: {df['Ship Mode'].isna().sum()}")
separator()
print(df['Ship Mode'].value_counts(dropna=False))

show_problem(4,'iii')
print('checking the missing values in quanity column ')
print(f"the number of missing values in quantity columns : {df['Quantity'].isna().sum()}")
print('''checking is the sales values are present for missing quantity values or not '
      'if not present we can impute with 0 because it it can effect our revenue if present then '
      'find the best method for it ,....................
      i found that there is no missing values in sales so find a best imputation method for this
       there are sub categories too so we have check that too ''')
print(df['Quantity'].describe())
print(df['Quantity'].skew())
separator()
print('''because the distribution is positively skewed
and mean is higher than median  so i choose median because it is less sensitive to 
higher values''')
missing_quantity = df[df['Quantity'].isna()]
print(f"the ids affected in quantity imputation:{missing_quantity['Order ID'].unique()}")

print(missing_quantity[['Category', 'Sub-Category', 'Sales Price', 'Discount', 'Profit']])
print(df.groupby('Sub-Category')['Quantity'].agg(['count', 'median', 'mean', 'std']).round(2))
print("Overall median:", df['Quantity'].median())
separator()
print(f'the overall and subcategory wise median is almost same so i choose median')
df['Quantity'] = df['Quantity'].fillna(df['Quantity'].median())
separator()
missing_after = df['Quantity'].isna().sum()

print(f"Missing values after imputation: {missing_after}")

show_problem(5,'ii')

li_name=df['Customer Name'].str.split()
df['Customer Name Masked']=li_name.str[0].str[0]+li_name.str[-1].str[0]
print(df['Customer Name Masked'])
show_problem(5,'i')
df.drop('Customer Name', axis=1, inplace=True)
print(df.T)
show_problem(5,'iii')
print('checking the currect data type of postal code column ')
separator()
print(df['Postal Code'].dtype)
df['Postal Code']=df['Postal Code'].astype('string').str.zfill(5)
print(f"after conversion : {df['Postal Code'].dtype}")
print(df['Postal Code'].str.len().value_counts())

show_problem(6,'i')
print(f"checking the currect data type of Quantity and sales price columns ")
print(f"{df[['Quantity','Sales Price']].dtypes}")
print(df[['Quantity','Sales Price']].describe())


print(np.dtype('float16').itemsize)
print(np.dtype('float32').itemsize)
print(np.dtype('float64').itemsize)
print("""
DATA TYPE OPTIMIZATION: SALES PRICE
==================================================

Original Data Type : float64
Selected Data Type : float16

JUSTIFICATION:

1. Sales Price is a numerical column containing
   floating-point values.

2. float16 requires only 2 bytes per value,
   compared with 8 bytes for float64.

3. This can reduce memory consumption by
   approximately 75%.

4. Reduced memory usage can improve memory
   efficiency when working with large datasets.

5. However, float16 has limited numerical precision.
   Therefore, precision loss must be validated before
   using it for financial calculations.

==================================================
""")
memory_before = df['Sales Price'].memory_usage(deep=True)
df['Sales Price'] = df['Sales Price'].astype('float16')
memory_after = df['Sales Price'].memory_usage(deep=True)
memory_saved = memory_before - memory_after
percentage_saved = (memory_saved / memory_before) * 100
separator()
print("MEMORY UTILIZATION VALIDATION SALES PRICE COLUMN")
print(f"Memory before conversion : {memory_before / 1024:.2f} KB")
print(f"Memory after conversion  : {memory_after / 1024:.2f} KB")
print(f"Memory saved             : {memory_saved / 1024:.2f} KB")
print(f"Memory reduction         : {percentage_saved:.2f}%")

separator()
print("""
JUSTIFICATION:

The Quantity column contains whole-number values with a maximum
value of 14. Therefore, int8 is sufficient to store these values.

The int8 data type requires only 1 byte per value, whereas the
default int64 requires 8 bytes per value, reducing memory usage
by approximately 87.5%.

This optimization becomes particularly effective when working
with large datasets containing millions of records, helping
reduce overall memory consumption and improve processing efficiency.
""")
memory_before = df['Quantity'].memory_usage(deep=True)
df['Quantity'] = df['Quantity'].astype('int8')
memory_after = df['Quantity'].memory_usage(deep=True)
memory_saved = memory_before - memory_after
percentage_saved = (memory_saved / memory_before) * 100
separator()
print("MEMORY UTILIZATION VALIDATION QUANTITY COLUMN")
print(f"Data Type: {df['Quantity'].dtype}")
print(f"Memory Before Conversion: {memory_before} bytes")
print(f"Memory After Conversion:  {memory_after} bytes")
print(f"Memory Saved:             {memory_saved} bytes")
print(f"Memory Reduction:         {percentage_saved:.2f}%")

show_problem(7,'i')
print(df['State'].unique())

from state_abbr_dict import state_abbr
df['State'] = (
    df['State']
    .str.replace(r'[^A-Za-z ]', '', regex=True)
    .str.strip()
    .str.upper()
    .replace(state_abbr)
)
print(df['State'].unique())
print(df.T)

show_problem(8,'i')
print(df['Discount'].describe())
print(''' i found because discount values are not 
           more than 1 so it is in percentage form ''')

df['Original Price'] = (df['Sales Price'] / (1 - df['Discount'])).round(2)
print(df.T)
negative_sales = df[df['Sales Price'] < 0]
separator()
print(negative_sales[
    ['Order ID', 'Order Date', 'Customer Name Masked',
     'Product Name', 'Sales Price', 'Quantity',
     'Discount', 'Profit']
].to_string(index=False))
print('''i found 3 records have negative values i
        considered these are due payments so nothing to do ''')
show_problem(8,'ii')

df['Total Sales']=(df['Sales Price']*df['Quantity']).round(2)

print(df['Total Sales'].head())



show_problem(8,'iii')
df['Total Profit']=(df['Profit']*df['Quantity']).round(2)
print(df.head())
#
show_problem(8,'iv')
df['Discount Price']=(df['Original Price']*df['Discount']).round(2)
print(df['Discount Price'])
#
show_problem(8,'v')
df['Total Discount']= df['Discount Price']*df['Quantity']
print(df.head())

show_problem(8,'vi')
conditions=[
    df['Days to Ship']==0,
    df['Days to Ship'].between(1,3),
    df['Days to Ship']>3
]
ch = ['Immediate', 'Urgent', 'Standard']
df['Shipping Urgency']=np.select(conditions, ch,default='Unknown')
print(df['Shipping Urgency'].value_counts())

show_problem(8,'vii')
# sorting the data by customers id then order date  in asc order
df=df.sort_values(['Customer ID','Order Date'],ascending=True)
df['Days Since Last Order'] = (df.groupby('Customer ID')['Order Date']
                               .diff().dt.days.astype('Int16'))
print(df.T)

show_problem(8,'viii')
df['Sales Price'] = df['Sales Price'].astype('float32')

df['Total Sales'] = df['Sales Price']

customer_summary=(df.groupby('Customer ID').agg(
    TotalSales=('Total Sales', 'sum'),
    TotalQuantity=('Quantity','sum'),
    TotalDiscount=('Total Discount','sum')
) ).reset_index().rename(columns={
'Customer ID': 'Customer ID',
        'TotalSales': 'Total Sales',
        'TotalQuantity': 'Total Quantity',
        'TotalDiscount': 'Total Discount'

})
print(customer_summary)



separator()
df=df.merge(customer_summary,on='Customer ID',how='left',suffixes=('_Order','_customer'))
print(df.T)


show_problem(9,'i')
q1=df['Sales Price'].quantile(.25)
q3=df['Sales Price'].quantile(.75)
iqr=q3-q1
lower_limit=q1-(1.5*iqr)
upper_limit=q3+(1.5*iqr)
outliers_in_sales=df.loc[(df['Sales Price']<lower_limit) | (df['Sales Price']>upper_limit)]
print("Q1:", q1)
print("Q3:", q3)
print("IQR:", iqr)
print("Lower Limit:", lower_limit)
print("Upper Limit:", upper_limit)
print("Total Outliers:", len(outliers_in_sales))
print("Percentage of Outliers:",
      round(len(outliers_in_sales) / len(df) * 100, 2), "%")

print('''
     the IQR identified 1167 potential outliers of 11 % and the upper boundary is 
     499 and lower boundary -271.99 . because problem statement don't tell us the 
     records are outliers. these can be genuine transactions so i will keep these records
     as it is 
     df['Sales Price Capped'] = df['Sales Price'].clip(
     lower=lower_limit,
      upper=upper_limit
 
  if confirmed by stakeholder i will use this method 
''')
show_problem(9,'ii')
from remove_outliers import  remove_outliers
cleaned_data=remove_outliers(df,'Sales Price')
print(cleaned_data)
show_problem(10,'i')

sale_profit_sum=df.pivot_table(index='Customer ID',values=
['Total Sales_Order','Total Profit'],aggfunc='sum').reset_index()
print(sale_profit_sum)

sale_profit_sum['Sales_Quantile']=pd.qcut(sale_profit_sum['Total Sales_Order'].rank(method='first'),
                                          q=5,labels=[1,2,3,4,5])
sale_profit_sum['Profit_Quantile']=pd.qcut(sale_profit_sum['Total Profit'].rank(method='first'),q=5,labels=[1,2,3,4,5])

print(sale_profit_sum['Sales_Quantile'].value_counts().sort_index())

print(sale_profit_sum['Profit_Quantile'].value_counts().sort_index())
separator()
show_problem(10,'ii')
cross_tab=pd.crosstab(sale_profit_sum['Sales_Quantile'],sale_profit_sum['Profit_Quantile'])
print(cross_tab)


show_problem(11,'i')
top_products=df.groupby('Product Name')['Total Profit'].sum()
top_10=top_products.nlargest(10).reset_index()
top_10.index=range(1,len(top_10)+1)
top_10.columns=['Product Name','Highest Profit']
bottom_10=top_products.nsmallest(10).reset_index()
bottom_10.index=range(1,len(bottom_10)+1)
bottom_10.columns=['Product Name','Loss']
print(top_10)
print(bottom_10)

plt.figure(figsize=(12, 7))
plt.barh(top_10['Product Name'], top_10['Highest Profit'])
plt.title('Top 10 Most Profitable Products')
plt.xlabel('Total Profit')
plt.ylabel('Product Name')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()
separator()
plt.figure(figsize=(12, 7))

plt.barh(bottom_10['Product Name'], bottom_10['Loss'])
plt.title('Top 10 Loss-Making Products')
plt.xlabel('Total Loss')
plt.ylabel('Product Name')
plt.gca().invert_yaxis()
plt.axvline(x=0, linewidth=1)
plt.tight_layout()
plt.show()

separator()
plt.figure(figsize=(12, 7))

sns.scatterplot(
    data=df,
    x='Sales Price',
    y='Profit',
    hue='Category',
    alpha=0.6
)

sns.regplot(
    data=df,
    x='Sales Price',
    y='Profit',
    scatter=False,
    color='black',
    line_kws={'linewidth': 2}
)

plt.title('Sales vs Profit with Regression Line')
plt.axhline(y=0, color='red', linestyle='--')
plt.tight_layout()
plt.show()

correlation = df['Sales Price'].corr(df['Profit'])

print(f"Correlation: {correlation:.3f}")
print('''as sales increase profit tends to increase but
        however the relation is not very strong .some
        high sales transactions still gernate losses .
        so sales alone cannot reliable predict profitability''')

separator()
df['Total Sales'] = df['Sales Price'] * df['Quantity']
df['Total Profit'] = df['Profit'] * df['Quantity']
product_summary = df.groupby('Product Name').agg(
    Total_Sales=('Total Sales', 'sum'),
    Total_Profit=('Total Profit', 'sum')
).reset_index()
sns.jointplot(data=product_summary,x='Total_Sales',y='Total_Profit',kind='scatter',
    height=9,alpha=0.6,s=40)
plt.suptitle('Joint Distribution of Total Sales and Total Profit by Product',y=1.02)
plt.show()

show_problem(11,'ii')
total_sale_profit=pd.pivot_table(df,index='Category',columns='Segment',
                                 values=['Total Sales','Total Profit'],aggfunc='sum')
pd.set_option('display.float_format', '{:,.2f}'.format)

print(total_sale_profit)
plt.figure(figsize=(10, 6))

sns.heatmap(
    total_sale_profit['Total Profit'],
    annot=True,
    fmt=',.0f',
    cmap='RdYlGn',
    linewidths=0.5,
    cbar_kws={'label': 'Total Profit'}
)

plt.title('Total Profit by Category and Customer Segment')
plt.xlabel('Customer Segment')
plt.ylabel('Product Category')

plt.tight_layout()
plt.show()
segment_profit = total_sale_profit['Total Profit'].sum()
highest_segment = segment_profit.idxmax()
lowest_segment = segment_profit.idxmin()

print("Highest Profit Segment:", highest_segment)
print("Highest Profit:", segment_profit.max())

print("Lowest Profit Segment:", lowest_segment)
print("Lowest Profit:", segment_profit.min())


category_performance=df.pivot_table(values=('Total Profit','Total Sales')
                                    ,index=('Category','Segment'),aggfunc='sum')
category_performance.sort_values(
    by='Total Profit',
    ascending=False
)
print(category_performance)

show_problem(11,'iii')
urgency_count = df['Shipping Urgency'].value_counts()

plt.figure(figsize=(8, 8))

plt.pie(
    urgency_count,
    labels=urgency_count.index,
    autopct='%1.1f%%',
    startangle=90,
    explode=[0.05] * len(urgency_count),
    shadow=True
)

plt.title('Distribution of Orders by Shipping Urgency')
plt.tight_layout()
plt.show()

separator()
plt.figure(figsize=(12, 7))

sns.violinplot(
    data=df,
    x='Days to Ship',
    y='Total Profit',
    inner='quartile',
    cut=0
)

plt.title('Distribution of Total Profit by Days to Ship')
plt.xlabel('Days to Ship')
plt.ylabel('Total Profit')

plt.tight_layout()
plt.show()
separator()

plt.figure(figsize=(12, 7))

sns.barplot(
    data=df,
    x='Ship Mode',
    y='Total Profit',
    hue='Region',
    estimator='sum',
    errorbar=None
)

plt.title('Shipping Mode Profitability Across Regions')
plt.xlabel('Shipping Mode')
plt.ylabel('Total Profit')
plt.legend(title='Region')

plt.tight_layout()
plt.show()

separator()

shipping_pivot = pd.pivot_table(
    df,
    index='Region',
    columns='Ship Mode',
    values=['Order ID', 'Total Sales', 'Total Profit'],
    aggfunc={
        'Order ID': 'nunique',
        'Total Sales': 'sum',
        'Total Profit': 'sum'
    },
    fill_value=0
)

print(shipping_pivot)
separator()
order_count = shipping_pivot['Order ID']
most_preferred = order_count.idxmax(axis=1)
print("Most Preferred Shipping Mode by Region:")
print(most_preferred)
separator()
profit = shipping_pivot['Total Profit']

most_profitable = profit.idxmax(axis=1)

print("Most Profitable Shipping Mode by Region:")
print(most_profitable)
separator()
least_profitable = profit.idxmin(axis=1)

print("Least Profitable Shipping Mode by Region:")
print(least_profitable)
separator()
for region in order_count.index:

    print(f"\nRegion: {region}")

    print("Most Preferred:", order_count.loc[region].idxmax())

    print("Most Profitable:", profit.loc[region].idxmax())

    print("Least Profitable:", profit.loc[region].idxmin())

show_problem(11,'iv')
import plotly.express as px
state_summary = (
    df.groupby('State')[['Total Sales_Order', 'Total Profit']]
    .sum()
    .reset_index()
)
fig = px.choropleth(
    state_summary,
    locations='State',
    locationmode='USA-states',
    color='Total Sales_Order',
    scope='usa',
    color_continuous_scale='Blues',
    hover_name='State',
    hover_data=['Total Sales_Order', 'Total Profit'],
    title='Total Sales by US State'
)

fig.show()

state_summary = state_summary.sort_values(
    by='Total Sales_Order', ascending=False
)

plt.figure(figsize=(14, 10))

sns.barplot(
    data=state_summary,
    x='Total Sales_Order',
    y='State',
    color='green'
)

plt.title('Total Sales by US State', fontsize=16)
plt.xlabel('Total Sales')
plt.ylabel('State')

plt.tight_layout()
plt.show()

print(df.T)

separator()
state_profit = pd.pivot_table(
    df,
    index='State',
    values='Total Profit',
    aggfunc='sum'
)

state_profit = state_profit.sort_values(
    by='Total Profit',
    ascending=False
)

print(state_profit)
separator()
top_5 = state_profit.nlargest(5, 'Total Profit')

print("Top 5 Most Profitable States:")
print(top_5)
separator()
bottom_5 = state_profit.nsmallest(5, 'Total Profit')

print("Bottom 5 Least Profitable States:")
print(bottom_5)
separator()
highest_state = state_profit['Total Profit'].idxmax()
lowest_state = state_profit['Total Profit'].idxmin()

print("Highest Profit State:", highest_state)
print("Highest Profit:", state_profit.loc[highest_state, 'Total Profit'])

print("Lowest Profit State:", lowest_state)
print("Lowest Profit:", state_profit.loc[lowest_state, 'Total Profit'])
plt.figure(figsize=(14, 10))

sns.barplot(
    data=state_profit.reset_index(),
    x='Total Profit',
    y='State',
    color='green'
)

plt.title('State-wise Profitability')
plt.xlabel('Total Profit')
plt.ylabel('State')
plt.axvline(x=0, color='red', linestyle='--')

plt.tight_layout()
plt.show()

separator()
from sklearn.preprocessing import LabelEncoder

le = LabelEncoder()

df['State_Encoded'] = le.fit_transform(df['State'])

print(df[['State', 'State_Encoded']].drop_duplicates().sort_values('State_Encoded'))
correlation = df[['State_Encoded', 'Total Profit']].corr()

print(correlation)
plt.figure(figsize=(7, 5))

sns.heatmap(
    correlation,
    annot=True,
    cmap='RdYlGn',
    fmt='.3f'
)

plt.title('Correlation between State and Total Profit')
plt.tight_layout()
plt.show()

show_problem(11,'v')
from matplotlib.ticker import PercentFormatter
sns.regplot(
    data=df,
    x='Discount',
    y='Total Profit',
    scatter_kws={'alpha': 0.4, 's': 35},
    line_kws={'color': 'red', 'linewidth': 2}
)

plt.title('Impact of Discounts on Profitability', fontsize=16)
plt.xlabel('Discount')
plt.ylabel('Total Profit')

plt.gca().xaxis.set_major_formatter(PercentFormatter(1))

plt.axhline(y=0, color='black', linestyle='--')
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
separator()
price_comparison = df.groupby('Category')[['Original Price', 'Sales Price']].mean().reset_index()

plt.figure(figsize=(10, 6))

sns.lineplot(
    data=price_comparison,
    x='Category',
    y='Original Price',
    marker='o',
    label='Original Price',
    linewidth=2
)

sns.lineplot(
    data=price_comparison,
    x='Category',
    y='Sales Price',
    marker='o',
    label='Discounted Price',
    linewidth=2
)

plt.title('Original Price vs Discounted Price by Category')
plt.xlabel('Product Category')
plt.ylabel('Average Price')
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

show_problem(11,'vi')
yearly_trend = df.groupby(df['Order Date'].dt.year)[
    ['Total Sales', 'Total Profit']
].sum()

yearly_trend.plot(
    kind='line',
    marker='o',
    figsize=(12, 6),
    linewidth=2
)

plt.title('Yearly Sales and Profit Trends')
plt.xlabel('Year')
plt.ylabel('Amount')
plt.grid(alpha=0.3)
plt.legend()
plt.tight_layout()
plt.show()

separator()
monthly_orders = (
    df.groupby(df['Order Date'].dt.month)['Order ID']
    .nunique()
)

monthly_orders.index = pd.Index(
    ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
     'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
    name='Month'
)

monthly_orders.plot(
    kind='bar',
    figsize=(12, 6)
)

plt.title('Monthly Order Frequency')
plt.xlabel('Month')
plt.ylabel('Number of Orders')
plt.xticks(rotation=45)
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.show()

separator()
yearly_growth = df.groupby(
    df['Order Date'].dt.year
)[['Total Sales', 'Total Profit']].sum()

yearly_growth['Sales Growth %'] = (
    yearly_growth['Total Sales'].pct_change() * 100
)

yearly_growth['Profit Growth %'] = (
    yearly_growth['Total Profit'].pct_change() * 100
)

print(yearly_growth.round(2))
