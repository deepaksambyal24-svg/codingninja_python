import pandas as pd
import numpy as np
import scipy.stats as stats
import seaborn as sns
import matplotlib.pyplot as plt
df=pd.read_csv('fraud_data.csv')
pop=df['amt'].dropna().to_numpy()
samples=np.random.choice(pop,size=(500,1000),replace=True)
pop_mean=np.mean(samples)
sampling_mean_dist=[]
for n in samples:
    mean=n.mean()
    sampling_mean_dist.append(mean)




print(sampling_mean_dist)
sns.histplot(sampling_mean_dist,bins=30,kde=True )
plt.title('Sampling Distribution of Sample mean')
plt.xlabel('Sampling distribution')
plt.ylabel('Frequency')
plt.show()

samples=np.random.choice(pop,size=(500,1000),replace=True)
sample_size=[100,500,1000,5000]
v_samle=[]
for n in sample_size:
    sample_=np.random.choice(pop,size=n,replace=True)
    standard_error=np.std(sample_)/np.sqrt(n)
    sns.lineplot(standard_error,n)
    plt.show()

