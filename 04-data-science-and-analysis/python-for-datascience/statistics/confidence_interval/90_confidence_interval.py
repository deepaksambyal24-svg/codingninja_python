import numpy as np

n=25
x_bar=15
s=2
se=s/np.sqrt(n)
deg_of_freedom=25-1
t=2.797
me=t*0.4

lower=x_bar-me
upper=x_bar+me
print(lower,upper)
