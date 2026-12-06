import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from scipy import stats
df=pd.read_csv('fraud_data.csv')
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("fraud_data.csv")

# Step 1: Take a random sample to observe the original distribution
population = df['amt'].dropna().sample(n=10000, random_state=42)

# Plot original distribution
sns.histplot(population, kde=True)
plt.title("Original Distribution of Transaction Amount")
plt.xlabel("Transaction Amount")
plt.show()


# Step 2: Define sample sizes
sample_sizes = [10, 30, 50]

# Number of samples to generate
num_samples = 1000

# Step 3: Generate sampling distributions
fig, axes = plt.subplots(1, 3, figsize=(18, 5))

for i, size in enumerate(sample_sizes):

    sample_means = []

    for j in range(num_samples):

        # Take a random sample
        sample = population.sample(n=size, replace=False)

        # Calculate sample mean
        sample_mean = sample.mean()

        sample_means.append(sample_mean)

    # Plot sampling distribution
    sns.histplot(sample_means, kde=True, ax=axes[i])

    axes[i].set_title(f"Sample Size = {size}")
    axes[i].set_xlabel("Sample Means")
    axes[i].set_ylabel("Frequency")

plt.tight_layout()
plt.show()
