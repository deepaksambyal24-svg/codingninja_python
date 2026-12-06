import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from scipy import stats
df=pd.read_csv('fraud_data.csv')
print(df['is_fraud'].unique())
df['is_fraud'] = df['is_fraud'].str[0].astype(int)

frad_pro=df['is_fraud'].mean()
print(frad_pro)
num_samples=1000
mean_sam=[]
for i in range(num_samples):
    samples= df['is_fraud'].sample(n=500)
    mean_sam.append(np.mean(samples))
# Plot sampling distribution
sns.histplot(mean_sam, kde=True)

plt.title('Sampling Distribution of Fraudulent Proportions')
plt.xlabel('Sample Proportion')
plt.ylabel('Frequency')
plt.show()

mean_sampling=np.mean(mean_sam)
print(mean_sampling)

se=np.sqrt((frad_pro* (1-frad_pro))/ 500)

print(f'standard deviation of the sampling distribution: {se}')



