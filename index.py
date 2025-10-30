import pandas as pd

df = pd.read_csv('your_dataset.csv')


filtered_df = df[df['Sales'] > 1000]


grouped = df.groupby('Region')['Sales'].sum().reset_index()


df['Profit Margin'] = df['Profit'] / df['Sales']


sorted_df = df.sort_values(by='Profit Margin', ascending=False)


sorted_df.to_csv('processed_data.csv', index=False)