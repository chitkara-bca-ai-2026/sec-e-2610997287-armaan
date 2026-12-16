
import numpy as np

print("=" * 45)
print("       SCIENTIFIC DATA PROCESSING TOOL")
print("=" * 45)

# Step 1: Accept experimental readings
n = int(input("\nHow many readings do you want to enter? "))

readings = []

for i in range(n):
    value = float(input(f"Enter reading {i + 1}: "))
    readings.append(value)

# Step 2: Convert list into NumPy array
arr = np.array(readings)

# Step 3: Display original array and its properties
print("\n--- Array Details ---")

print("Original Readings :", arr)
print("Dimensions (ndim) :", arr.ndim)
print("Shape             :", arr.shape)
print("Total Items (size):", arr.size)
print("Data Type (dtype) :", arr.dtype)

# Step 4: Create baseline array of zeros
baseline = np.zeros(n)

print("Baseline (Zeros)  :", baseline)

# Step 5: Accept adjustment values
print("\n--- Adjust Readings ---")

offset = float(input("Enter adjustment value to add (e.g., 2.5): "))
factor = float(input("Enter multiplier value to scale (e.g., 1.5): "))

# Step 6: Perform vectorized adjustments
adjusted_add = arr + offset
adjusted_multiply = arr * factor

# Step 7: Display adjusted arrays
print("\n--- Adjusted Arrays ---")

print(f"After adding {offset} :", adjusted_add)
print(f"After multiplying by {factor}:", adjusted_multiply)

print("=" * 45)
