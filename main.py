import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

sales = pd.read_csv('Sales.csv')

total_revenue = sales['Revenue'].sum()
avg_unit_price = sales['Unit Price'].sum()
orders_per_category = sales.groupby ('Category') ['Order_ID'].count()


print('----Analiza sprzedazy-----')
print(f'Łączny przychód: {total_revenue}')
print(f'Średnia cena jednostkowa: {avg_unit_price:.2f}')
print('Liczba zamówień w każdej kategorii:')
print(orders_per_category)

sales['Order_Date'] = pd.to_datetime(sales['Order_Date'])
revenue_by_month = sales.groupby(sales['Order_Date'].dt.to_period('M'))['Revenue'].sum()

plt.figure(figsize=(10,5))
revenue_by_month.plot(kind='line', marker='o')
plt.title('Trend miesieczny przychodu')
plt.xlabel('Miesiac')
plt.ylabel('Przychod')
plt.grid(True)
plt.show()



marketing = pd.read_csv('Marketing.csv')

correlation = marketing['Spend'].corr(marketing['Conversions'])
print('---Analiza Marketingu---')
print(f'korelacja miedzy wydatkami a konwersjami : {correlation:.2f}')

plt.figure(figsize=(8,5))
plt.scatter(marketing['Spend'], marketing['Conversions'], color='blue')

plt.title('Wydatki a konwersje')
plt.xlabel('Wydatki')
plt.ylabel('Konwersje')
plt.grid(True)
plt.show()

logistics = pd.read_csv('Logistics.csv')

overall_avg_delivery = logistics['Delivery_Time'].mean()
print('---Analiza Logistyki----')
print(f'Średni czas dostawy ogólny; {overall_avg_delivery: .2f} dni')

avg_delivery_by_transport = logistics.groupby('Transport Type')['Delivery_Time'].mean()
print (avg_delivery_by_transport)

bins = [0,300,800,np.inf]
labels = ['0-300 km', '300-800 km', '>800 km']
logistics['Distance_Range'] = pd.cut(logistics['Distance_km'], bins=bins, labels=labels)
avg_delivery_by_distance = logistics.groupby('Distance_Range')['Delivery_Time'].mean()
print('Średni czas dostawy według przedziału dystanów:')
print(avg_delivery_by_distance)

plt.figure(figsize=(8,5))
sns.boxplot(x='Transport Type', y='Delivery Time', data=logistics)
plt.title('Czas dostawy wg. rodzaju transportu')
plt.ylabel('Czas dostawy w dniach')

plt.figure(figsize=(8,5))
plt.scatter(logistics['Distance_km'], logistics['Delivery_Time'],alpha=0.6, color='red')
plt.title('Dystans a czas dostawy')
plt.xlabel('Dystans[km]')
plt.ylabel('Czas dostawy[dni]')
plt.grid(True)
plt.show()