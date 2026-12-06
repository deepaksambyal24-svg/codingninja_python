import numpy as np
from scipy.stats import norm

# Define Python Function

def confiden_interval (sample):

# Finally print the Confidence Interval
        x_bar=np.mean(sample)
        s=np.std(sample,ddof=1)
        n=len(sample)
        z_value=norm.ppf(0.975)

        se=s/np.sqrt(n)
        lower = x_bar - z_value * se
        upper = x_bar + z_value * se

        return (lower,upper)
sample=[78, 82, 85, 89, 92, 76, 80, 84, 88, 91]
print(confiden_interval(sample))