# Temperature Analysis with NumPy

## 📌 Overview
This project demonstrates how to use **NumPy** for analyzing temperature data across multiple cities and days.  
It covers basic array operations, statistical calculations, filtering, and masking values.

The dataset is a 2D NumPy array where:
- Each **row** represents a day.
- Each **column** represents a city’s recorded temperature.

---

## 🛠 Features
The script performs the following operations:

1. **Array Properties**
   - Prints the shape (rows × columns).
   - Prints the number of dimensions.

2. **City-wise Analysis**
   - Calculates average temperature for each city.
   - Counts how many days City 2 was warmer than its average.

3. **Day-wise Analysis**
   - Finds the maximum temperature for each day.
   - Identifies the hottest day and its temperature.

4. **Filtering & Masking**
   - Extracts days where City 1’s temperature is below 21°C.
   - Masks (replaces with `NaN`) all temperatures below 20°C.

5. **Comparisons**
   - Computes the daily temperature difference between City 1 and City 3.

---