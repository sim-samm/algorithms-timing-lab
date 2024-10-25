# Re-import necessary libraries after environment reset
import numpy as np
from scipy.stats import linregress

# Redefine data
x = np.array([10, 100, 1000, 2000, 3000, 4000, 5000, 6000, 7000, 8000, 9000, 10000])
y = np.array([2.2499996703118086e-05, 0.001425791997462511, 0.15686333298799582, 0.6555402090016287, 
              1.4264274169981945, 2.5432978339958936, 4.009190749988193, 5.758780459000263, 
              7.787430583994137, 10.280302958009997, 12.98085233400343, 16.066412958985893])

# Transform x and y to a logarithmic scale
log_x = np.log10(x)
log_y = np.log10(y)

# Perform linear regression on the log-transformed data
slope, intercept, r_value, p_value, std_err = linregress(log_x, log_y)

# Return slope, intercept, R-squared, and standard error
slope, intercept, r_value**2, std_err
print(f"The slope is: {slope}")