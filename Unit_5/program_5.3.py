import matplotlib.pyplot as plt

months = ['Jan','Feb','Mar','Apr','May','Jun',
          'Jul','Aug','Sep','Oct','Nov','Dec']

revenue = [20,25,22,30,35,32,40,38,45,50,48,55]
expenses = [12,15,14,18,20,19,22,23,25,28,27,30]
profit = [r-e for r,e in zip(revenue, expenses)]
ads = [5,7,6,8,10,9,12,11,13,15,14,16]

categories = ['Electronics','Clothing','Food','Books']
sales = [500,400,300,200]

orders = [100,150,200,250,300,350,400,450,500,550]

fig, ax = plt.subplots(2, 2, figsize=(10, 7))

ax[0,0].plot(months, revenue, label='Revenue')
ax[0,0].plot(months, expenses, label='Expenses')
ax[0,0].set_title("Monthly Revenue & Expenses")
ax[0,0].legend()

ax[0,1].scatter(ads, profit)
ax[0,1].set_title("Advertising vs Profit")
ax[0,1].set_xlabel("Advertising")
ax[0,1].set_ylabel("Profit")

ax[1,0].bar(categories, sales)
ax[1,0].set_title("Category Sales")

ax[1,1].hist(orders, bins=5, edgecolor='black')
ax[1,1].set_title("Order Value Distribution")

fig.suptitle("Business Analytics Dashboard")
plt.tight_layout()
plt.savefig("dashboard.png", dpi=300)
plt.show()