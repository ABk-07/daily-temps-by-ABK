import numpy as np

# Create a 2D NumPy array where each row represents a day
# and each column represents a city’s temperature
temps = np.array([
    [21, 23, 19],
    [22, 25, 20],
    [20, 24, 18],
    [19, 22, 21],
    [18, 21, 20],
    [20, 22, 19],
    [21, 24, 18],
    [22, 25, 20],
    [23, 26, 21],
    [24, 27, 22]
])

# Print the shape of the array (rows, columns)
print("Shape:", temps.shape)          

# Print the number of dimensions (2D array → ndim = 2)
print("Dimensions:", temps.ndim)      

# Calculate average temperature for each city (column-wise mean)
city_avg = np.mean(temps, axis=0)
print("City-wise averages:", city_avg)

# Find the maximum temperature for each day (row-wise max)
day_max = np.max(temps, axis=1)
print("Day-wise maximums:", day_max)

# Filter days where City 1’s temperature is below 21°C
cool_days = temps[temps[:,0] < 21]
print("Cool days (City 1 < 21°C):\n", cool_days)

# Find the index of the hottest temperature in the whole dataset
hottest_day_index = np.argmax(temps)
# Convert flat index into row/column coordinates
row, col = np.unravel_index(hottest_day_index, temps.shape)
print("Hottest day row index:", row, "with temp:", temps[row, col])

# Calculate temperature difference between City 1 and City 3 for each day
temp_diff = temps[:,0] - temps[:,2]
print("Temperature difference (City1 - City3):", temp_diff)

# Calculate average temperature of City 2
city2_avg = np.mean(temps[:,1])
# Count how many days City 2 was warmer than its average
warmer_days = np.sum(temps[:,1] > city2_avg)
print("Days City 2 warmer than average:", warmer_days)

# Convert temps to float so we can use NaN
masked_temps = temps.astype(float)  
# Replace all values below 20 with NaN (masking cooler temps)
masked_temps[masked_temps < 20] = np.nan
print("Masked temps:\n", masked_temps)
