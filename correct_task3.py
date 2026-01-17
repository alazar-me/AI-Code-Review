# Write your corrected implementation for Task 3 here.
# Do not modify `task3.py`.
def average_valid_measurements(values):
    if not values:
        raise ValueError("Empty list")

    total = 0.0
    valid_count = 0
    
    for v in values:
        if v is not None:
            total += float(v)
            valid_count += 1
    
    if valid_count == 0:
        raise ValueError("No valid values")
    
    return total / valid_count