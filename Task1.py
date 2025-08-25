import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# Example dataset
data = pd.DataFrame({
    "Region": ["North", "South", "East", "West"],
    "Sales": [250, 400, 300, 200]
})

# Bar chart
sns.barplot(x="Region", y="Sales", data=data, palette="viridis")
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.show()
