# binary_counter.py
# Assignment 1: Binary Counter
# Your Name: tristan
# Date: 9/5/2025

print("Binary Counter from 0 to 10")
print("=" * 30)
print()

# TODO: Add print statements for each number from 0 to 10

for i in range(11):
    binary = bin(i)[2:]
    print(f"Decimal: {i:<2} →  Binary: {binary}")