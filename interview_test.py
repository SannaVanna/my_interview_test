import sqlite3
import random
from collections import Counter

colors = [
        'GREEN', 'YELLOW', 'GREEN', 'BROWN', 'BLUE', 'PINK', 'BLUE', 'YELLOW', 'ORANGE', 'CREAM', 'ORANGE', 'RED', 'WHITE', 'BLUE', 'WHITE', 'BLUE', 'BLUE', 'BLUE', 'GREEN',
        'ARSH', 'BROWN', 'GREEN', 'BROWN', 'BLUE', 'BLUE', 'BLEW', 'PINK', 'PINK', 'ORANGE', 'ORANGE', 'RED', 'WHITE', 'BLUE', 'WHITE', 'WHITE', 'BLUE', 'BLUE', 'BLUE',
        'GREEN', 'YELLOW', 'GREEN', 'BROWN', 'BLUE', 'PINK', 'RED', 'YELLOW', 'ORANGE', 'RED', 'ORANGE', 'RED', 'BLUE', 'BLUE', 'WHITE', 'BLUE', 'BLUE', 'WHITE', 'WHITE',
        'BLUE', 'BLUE', 'GREEN', 'WHITE', 'BLUE', 'BROWN', 'PINK', 'YELLOW', 'ORANGE', 'CREAM', 'ORANGE', 'RED', 'WHITE', 'BLUE', 'WHITE', 'BLUE', 'BLUE', 'BLUE', 'GREEN',
        'GREEN', 'WHITE', 'GREEN', 'BROWN', 'BLUE', 'BLUE', 'BLACK', 'WHITE', 'ORANGE', 'RED', 'RED', 'RED', 'WHITE', 'BLUE', 'WHITE', 'BLUE', 'BLUE', 'BLUE', 'WHITE'
        ]


# 1. Find the mean color
def mean_color(data):
    # Convert to numbers for calculation
    color_map = {color: index for index, color in enumerate(set(data))}
    nums = [color_map[c] for color in data]
    mean_index = sum(nums) // len(nums)
    # Reverse lookup: number -> color
    reverse_map = {value: key for key, value in color_map.items()}
    return reverse_map[mean_index]


# 2. Most worn color (Mode)
def most_worn_color(data):
    counter = Counter(data)
    return counter.most_common(1)[0]  # (color, count)


# 3. Median color
def median_color(data):
    sorted_data = sorted(data)
    n = len(sorted_data)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_data[mid - 1], sorted_data[mid])
    else:
        return sorted_data[mid]


# 4. Variance (bonus)
def color_variance(data):
    counter = Counter(data)
    frequency = list(counter.values())
    mean = sum(frequency) / len(frequency)
    variance = sum((x - mean) ** 2 for x in frequency) / len(frequency)
    return variance


# 5. Probability of Red
def probability_of_red(data):
    return data.count("Red") / len(data)


# 6. Save to SQLite
def save_to_sqlite(data):
    conn = sqlite3.connect("colors.db")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS colors (color TEXT, frequency INTEGER)")
    counter = Counter(data)

    # Insert values
    for color, frequency in counter.items():
        cursor.execute("INSERT INTO colors (color, frequency) VALUES (?, ?)", (color, frequency))

    conn.commit()
    conn.close()


# 7. Recursive search
def recursive_search(lst, target, index=0):
    if index >= len(lst):
        return False
    if lst[index] == target:
        return True
    return recursive_search(lst, target, index + 1)


# 8. Random 4-digit binary number to base 10
def binary_to_decimal():
    binary = "".join(random.choice("01") for _ in range(4))
    return binary, int(binary, 2)


# 9. First 50 Fibonacci numbers sum
def fibonacci_sum(n=50):
    a, b = 0, 1
    total = 0
    for _ in range(n):
        total += a
        a, b = b, a + b
    return total


# ==========================

print("1. Mean color:", mean_color(colors))
print("2. Most worn color:", most_worn_color(colors))
print("3. Median color:", median_color(colors))
print("4. Variance of colors:", color_variance(colors))
print("5. Probability of Red:", probability_of_red(colors))

save_to_sqlite(colors)
print("6. Colors saved to SQLite database 'colors.db'.")

numbers = [1, 3, 5, 7, 9]
print("7. Recursive search for 5:", recursive_search(numbers, 5))

binary, decimal = binary_to_decimal()
print(f"8. Random binary: {binary}, Decimal: {decimal}")

print("9. Sum of first 50 Fibonacci numbers:", fibonacci_sum())
