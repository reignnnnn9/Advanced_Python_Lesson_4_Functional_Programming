# Lambda function
lambda x: x**2
# ^ Same thing as below
# As a function
def square(num):
    return num ** 2

# =========================================

# Lambda Function Anatomy:

# Format -- lambda arguments: expression

# Keyword input     what to return

# Examples:
lambda x: x * 2                     # Double a number
lambda x, y: x + y                  # Add 2 numbers
lambda name: name.upper()           # Convert to uppercase
lambda item: item['price'] > 10     # Check if price > 10

# Traditional Function Approach
def calculate_tax(price):
    return price * 0.08

def is_adult(age):
    return age >= 18

def format_name(first, last):
    return f"{last}, {first}"

#Equivalent Lambda Functions
calculate_tax2 = lambda price: price * 0.08

is_adult2 = lambda age: age >= 18

format_name2 = lambda first, last: f"{last}, {first}"

products = [
    {"name": 'laptop', 'price': 999.99},
    {"name": 'mouse', 'price': 25.99},
    {"name": 'keyboard', 'price': 89.99},
]

sorted_products = sorted(products, key = lambda item: item['price'])
print(f"Cheapest: {sorted_products[0]["name"]}") # Above sorts by price so new index is 0

# =========================================

# Pattern 1: Sorting with custom keys
students = [
    {'name': 'Jerry', 'grade': 93, 'age': 21},
    {'name': 'Marie', 'grade': 75, 'age': 24},
    {'name': 'Anna', 'grade': 75, 'age': 35},
    {'name': 'Frank', 'grade': 80, 'age': 23},
    {'name': 'Mark', 'grade': 80, 'age': 30}
]

    # Sort by grade (descending)
by_grade = sorted(students, key = lambda s: s['grade'], reverse = True)

    # Sort by multiple criteria
by_grade_then_age = sorted(students, key = lambda s: (-s['grade'], s['age'])) # -s makes grades display in descending order

# =========================================

# Patter 2: Conditional Logic in Lambdas
assign_letter_grade = lambda score: 'A' if score >=  90 else 'B' if score >= 80 else 'C' if score >= 70 else 'F'

by_grade = sorted(students, key=lambda s: s['grade'], reverse=True)
by_grade2 = sorted(students, key=lambda s: -s['grade']) # Same as above

print(by_grade)
print(by_grade2)

by_grade_then_age = sorted(students, key = lambda x: (-x['grade'], -x['age'])) # Descending order by grade then by age
by_grade_then_age2 = sorted(students, key = lambda s: (s['grade'], s['age'])) # Ascending order by grade then by age

print(by_grade_then_age)
print(by_grade_then_age2)