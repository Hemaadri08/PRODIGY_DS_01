import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Load the dataset
# Replace 'population.csv' with the actual filename you downloaded
data = pd.read_csv("/content/API_SP.POP.TOTL_DS2_en_csv_v2_38144.csv", skiprows=4)

# Step 2: View available countries and latest year
# Let’s select a few countries and the population for a particular year (e.g., 2022)
selected_countries = ['India', 'China', 'United States', 'Indonesia', 'Brazil']
year = '2022'

# Step 3: Filter the dataset
filtered_data = data[data['Country Name'].isin(selected_countries)]

# Step 4: Create the bar chart
plt.figure(figsize=(10,6))
plt.bar(filtered_data['Country Name'], filtered_data[year], color='skyblue')
plt.title(f'Total Population of Selected Countries in {year}')
plt.xlabel('Country')
plt.ylabel('Population')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()