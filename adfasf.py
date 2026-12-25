import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('FuelConsumption (3).csv')

print(df.isnull().sum())
df.dropna(inplace=True)

df.info()

fuel_counts = df['FUELTYPE'].value_counts()
plt.figure(figsize=(7, 7))
plt.pie(
    fuel_counts,
    labels=fuel_counts.index,
    autopct='%1.1f%%',
    wedgeprops={'edgecolor': 'black', 'linewidth': 1.5}
)
plt.title('Distribution of Fuel Type')
plt.show()

class_counts = df['VEHICLECLASS'].value_counts()
plt.figure(figsize=(8, 8))
plt.pie(
    class_counts,
    labels=class_counts.index,
    autopct='%1.1f%%'
)
plt.title('Distribution of Vehicle Class')
plt.show()

plt.figure(figsize=(10, 5))
plt.plot(df['CO2EMISSIONS'])
plt.xlabel('Vehicle Index')
plt.ylabel('CO2 Emissions (g/km)')
plt.title('CO2 Emissions Readings Across Vehicles')
plt.show()
