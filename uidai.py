import pandas as pd
import matplotlib.pyplot as plt

# 1. Load your data
df = pd.read_csv(r'C:\Users\heyit\Downloads\Registered_device_april-may_25.csv')

# 2. Group the data by Technology Level (L0 vs L1)
# L1 is the newer, more secure version
tech_comparison = df.groupby('dev_level').agg({
    'success_perc': 'mean',
    'bio_failure_perc': 'mean'
}).reset_index()

print("--- Technology Comparison Results ---")
print(tech_comparison)

# 3. Create a chart showing why L1/L0 matters
plt.figure(figsize=(10,
6))
plt.bar(tech_comparison['dev_level'
], tech_comparison['success_perc'
], color=['#FF9999', '#66B2FF'
])
plt.title('Success Rate Comparison: L0 (Old) vs L1 (New) Devices')
plt.ylabel('Success %')
plt.ylim(85,
100) # Zoom in to see the difference clearly
plt.show()