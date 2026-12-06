import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from scipy import stats
df=pd.read_csv("fraud_data.csv")

sample_sizes =  [100,500,1000,5000]
std_amount=df['amt'].std().round(2)
print(std_amount)
print(sample_sizes)
se_values=[]
for sample in sample_sizes:
    se=std_amount/np.sqrt(sample).round(2)
    se_values.append(round(se, 2))
    print(f' for sample size {sample} the standard error is : {se}')

# Create DataFrame for visualization
se_df = pd.DataFrame({
    'Sample Size': sample_sizes,
    'Standard Error': se_values
})

# Plot
sns.lineplot(data=se_df, x='Sample Size', y='Standard Error', marker='o')

plt.title('Impact of Sample Size on Standard Error')
plt.xlabel('Sample Size')
plt.ylabel('Standard Error')
plt.grid(True)
plt.show()