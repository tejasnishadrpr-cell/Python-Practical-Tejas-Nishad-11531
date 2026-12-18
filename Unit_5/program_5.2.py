import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    'Name': ['A','B','C','D','E','F','G','H','I','J',
             'K','L','M','N','O','P','Q','R','S','T'],
    'Math': [80,70,90,60,85,75,95,65,88,72,81,69,92,78,84,73,89,67,96,76],
    'Python': [85,75,92,65,80,78,90,70,86,74,83,72,95,79,87,76,91,68,94,80],
    'Java': [78,68,88,62,82,72,93,67,84,70,80,71,90,76,85,74,87,65,95,78],
    'C': [82,72,91,64,86,76,94,69,89,73,84,70,93,77,88,75,90,66,97,79],
    'DBMS': [80,74,89,63,84,77,92,68,87,71,82,73,91,75,86,78,88,69,96,77]
})

subjects = ['Math','Python','Java','C','DBMS']

df['Total'] = df[subjects].sum(axis=1)
df['Percentage'] = df['Total'] / 5

df['Grade'] = pd.cut(df['Percentage'],
    bins=[-1,40,60,75,90,100],
    labels=['F','D','C','B','A'])

print(df)
print(df[subjects].mean())

# Bar chart
df[subjects].mean().plot(kind='bar', title='Subject Average')
plt.ylabel("Marks")
plt.grid()
plt.savefig("bar.png", dpi=300)
plt.show()

# Pie chart
df['Grade'].value_counts().plot(kind='pie', autopct='%1.1f%%',
                                explode=[0.1,0,0,0,0])
plt.title("Grade Distribution")
plt.savefig("pie.png", dpi=300)
plt.show()

# Histogram
plt.hist(df['Percentage'], bins=5, edgecolor='black')
plt.title("Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Students")
plt.grid()
plt.savefig("histogram.png", dpi=300)
plt.show()