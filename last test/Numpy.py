import numpy as np

# Create array with missing values
a = np.array([
    [1, 2, 3],
    [4, np.nan, 6],
    [np.nan, 8, 9]
])

# Save to CSV with float formatting (not string!)
np.savetxt('data_missing.csv', a, delimiter=',', fmt='%.1f')

# Read CSV and replace missing values with 0
data = np.genfromtxt('data_missing.csv', delimiter=',', filling_values=0)

print(data)
