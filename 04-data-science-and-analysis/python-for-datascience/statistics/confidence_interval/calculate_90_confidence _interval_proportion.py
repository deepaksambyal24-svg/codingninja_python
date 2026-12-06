import numpy as np
success=40
n=200
p=success/n

# z value for 90 % confidence is 1.645
z=1.645

#calculate the standard erro
se=np.sqrt((p*(1-p))/n)

# calculate the margin of error
me=z*se
lower=p-me
upper=p+me
print(lower, upper)