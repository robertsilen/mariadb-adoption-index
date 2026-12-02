import json
import pandas as pd

# Read the JSON data
with open('data/debian_popcon/raw.json', 'r') as f:
    data = json.load(f)

# Machines with mariadb-server installed per day: popcon splits them into
# vote (used regularly), old, recent and no_files, so all four are summed
mariadb_data = pd.DataFrame.from_dict(data['mariadb-server'], orient='index')
mariadb_data['total'] = mariadb_data['vote'] + mariadb_data['no_files'] + mariadb_data['old'] + mariadb_data['recent']
mariadb_data.index = pd.to_datetime(mariadb_data.index)

# Monthly value is the daily average, so months with missing days are not undercounted
monthly_totals = mariadb_data['total'].resample('ME').mean().round().astype(int)
monthly_df = monthly_totals.reset_index()
monthly_df.columns = ['month', 'debian_popcon']
monthly_df['month'] = monthly_df['month'].dt.strftime('%Y-%m')
monthly_df = monthly_df.sort_values('month', ascending=False)
monthly_df.to_csv('data/debian_popcon/monthly.csv', index=False)
