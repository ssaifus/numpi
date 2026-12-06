"""
Experiment code store for numpi.
Contains all experiments organized by experiment number and name.
"""

EXPERIMENTS = {
    1: {
        "name": "Python Sets & Comprehensions",
        "slug": "python_sets_comprehensions",
        "code": """# Experiment 1: Python Sets & Comprehensions
# 1A. Set Operations
set1 = {100, 200, 300, 400}
set1.add(500)
print(set1)
set1.remove(200)
print(set1)
set1.discard(700)  # won't throw an error if not found

list1 = [1, 2, 2, 3, 4, 4, 5]
set2 = set(list1)
print("Set 2:", set2, "(Eliminates the duplicates)")
print("List 1:", list1)

seta = {1, 2, 3, 4}
setb = {3, 4, 5, 6}
print("Union:", seta | setb)
print("Intersection:", seta & setb)

numbers = [1, 2, 4, 4, 5, 6, 8, 8, 9]
num_set = set(numbers)
real_set = set(range(1, 11))
print("Missing numbers are: ", real_set - num_set)
duplicates = set([x for x in numbers if numbers.count(x) > 1])
print("Duplicated elements are: ", duplicates)

# 1B. List & Nested Comprehensions
nums = [1, 2, 3, 4]
nums = [x * 10 for x in nums]
print(nums)

name = 'humayun'
print([char.upper() for char in name])

friends = ["sriju", "tani", "gupta"]
print([friend[0].upper() for friend in friends])

numbers_range = range(1, 11)
evens = [x for x in numbers_range if x % 2 == 0]
odds = [x for x in numbers_range if x % 2 != 0]
print("Evens:", evens)
print("Odds:", odds)

special = [x * 2 if x % 2 == 0 else x / 2 for x in numbers_range]
special_int = [x * 2 if x % 2 == 0 else x // 2 for x in numbers_range]
print(special)
print(special_int)

maze = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
for row in maze:
    for val in row:
        print(val, end=' ')
    print()
print("maze[2][2]: ", maze[2][2])
"""
    },
    2: {
        "name": "Python Lists, Slicing, Functions & Lambda",
        "slug": "python_lists_functions_lambda",
        "code": """# Experiment 2: Python Lists, Slicing, Functions & Lambda
my_list = ["musa", 25, True, 45.678]
print(my_list, len(my_list), my_list[2])

colors = ["purple", "teal", "magenta", "blue", "yellow"]
for color in colors:
    print(color, end=' ')
print()

# List methods: append, extend, insert, pop, remove, index, count, reverse, sort
list_a = []
list_a.append(70)
list_a.extend([10, 20, 60])
list_a.insert(1, 5)
print(list_a)
print(list_a.pop())
print(list_a.pop(1))
print(list_a)

nums = [10, 3, 40, 60, 5, 98, 5, 64, 69, 5]
nums.remove(5)
print(nums)

numbers = [10, 3, 40, 60, 5, 98, 5, 64, 69, 5, 100, 120, 119, 5, 168]
print(numbers.index(5))
print(numbers.index(5, 5))
print(numbers.index(5, 10, 15))
print(numbers.count(5))
numbers.reverse()
print("Reversed:", numbers)
numbers.sort()
print("Sorted:", numbers)

# Slicing
first_list = [1, 2, 3, 4, 5, 6]
print(first_list[3:], first_list[:3], first_list[2:5])
print(first_list[1::2], first_list[1:5:2], first_list[::2])
print(first_list[1::-1], first_list[5::-2], first_list[:1:-1], first_list[2::-1])

# Functions, map, filter, lambda, default args, **kwargs
def square_num(x):
    return x * x

l1 = [x for x in range(1, 10)]
l2 = list(map(square_num, l1))
print(l2)

result = list(map(lambda x: x * x, (1, 2, 3, 4)))
print(result)

num1 = [4, 5, 6, 10, 12, 15, 99, 100, 1, 21]
divby5 = list(filter(lambda x: x % 5 == 0, num1))
print(divby5)

from random import random
def flip_coin():
    return "TAILS" if random() >= 0.5 else "HEADS"
print(flip_coin())

def exponent(num, power=2):
    return num ** power
print(exponent(4), exponent(2, 5), exponent(power=4, num=3))

def fav_colors(**kwargs):
    for person, color in kwargs.items():
        print(f"{person}'s favorite color is {color}")
fav_colors(saif='blue', faiz='yellow', ravi='magenta')
"""
    },
    3: {
        "name": "Python Dictionaries & Data Modelling",
        "slug": "python_dictionaries_data_modelling",
        "code": """# Experiment 3: Python Dictionaries & Data Modelling
person = {
    'first_name': 'Humayun',
    'last_name': 'Kabir',
    'age': 25,
    'sex': 'Male',
    'married': False
}
print(person['first_name'], person['sex'])

for k, v in person.items():
    print(f"{k} : {v}")

# Copying, fromkeys, get, pop, popitem, update
individual = person.copy()
print("Same object?", person is individual, "Equal?", person == individual)
individual.clear()

new_user = {}.fromkeys(['name', 'score', 'email'], 'unknown')
print(new_user)
print(person.get('email'))

person.pop('married')
print(person.popitem())
individual.update(person)
print(individual)

# Nested Data Modelling (Playlist)
playlist = {
    'title': 'Patagonia Bus',
    'author': 'humayun',
    'songs': [
        {'song_title': 'Song One', 'artist': ['Artist1', 'Artist2'], 'duration': 4.12},
        {'song_title': 'Song Two', 'artist': ['Artist1'], 'duration': 2.53},
        {'song_title': 'Song Three', 'artist': ['Artist1', 'Artist2', 'Artist3'], 'duration': 5.69}
    ]
}
total_duration = sum(song['duration'] for song in playlist['songs'])
print("Total Duration:", round(total_duration, 2))

# Dictionary Comprehension
nums = {'a': 1, 'b': 2, 'c': 3}
print({key: value ** 2 for key, value in nums.items()})
print({x: x ** 2 for x in [1, 2, 3, 4, 5]})

str1, str2 = 'ABC', '123'
print({str1[i]: str2[i] for i in range(len(str1))})

num_list = [1, 2, 3, 4, 5, 6]
print({num: ("even" if num % 2 == 0 else "odd") for num in num_list})
"""
    },
    4: {
        "name": "Python Algorithms & Data Structures Assignment",
        "slug": "python_algorithms_assignment",
        "code": """# Experiment 4: Python Algorithms & Data Structures Assignment

# 4A. Matrix Multiplication without NumPy
def matrix_multiply(matrix1, matrix2):
    r1, c1 = len(matrix1), len(matrix1[0])
    r2, c2 = len(matrix2), len(matrix2[0])
    if c1 != r2:
        raise ValueError("Multiplication of the given matrices not possible.")
    result = [[0] * c2 for _ in range(r1)]
    for i in range(r1):
        for j in range(c2):
            for k in range(r2):
                result[i][j] += matrix1[i][k] * matrix2[k][j]
    return result

print("Matrix Product:", matrix_multiply([[1, 2], [3, 4]], [[5, 6], [7, 8]]))

# 4B. Flatten Nested List recursively
def flatlist(x_list):
    res = []
    for item in x_list:
        if isinstance(item, list):
            res.extend(flatlist(item))
        else:
            res.append(item)
    return res

nested = [1, [2, [3, 4], 5], 6, [7, [8, [9, 10], [11, 12, 13]]]]
print("Flattened:", flatlist(nested))

# 4C. Text-Based Inventory Management System
def run_inventory_demo():
    inventory = {}
    def add_item(name, qty):
        inventory[name] = inventory.get(name, 0) + qty
    def del_item(name):
        return inventory.pop(name, 0) != 0
    def upd_item(name, delta):
        if name in inventory:
            inventory[name] += delta
    def disp_sorted():
        for k, v in sorted(inventory.items()):
            print(f"{k}: {v}")
    add_item("Laptop", 5)
    add_item("Mouse", 15)
    upd_item("Mouse", -3)
    disp_sorted()

run_inventory_demo()

# 4D. Increasing Subsequence Selection
def incsubseq(x):
    a = x[0]
    res = [a]
    for i in range(1, len(x)):
        if x[i] > a:
            res.append(x[i])
            a = x[i]
    return res

print("Increasing Subsequence:", incsubseq([10, 22, 9, 33, 21, 50, 41, 60, 80]))

# 4E. Finding Anagrams via Backtracking
def find_anagrams_recursive(wordlist, target, index=0, result_list=None):
    if result_list is None:
        result_list = []
    if index == len(wordlist):
        return result_list
    if sorted(wordlist[index]) == sorted(target):
        result_list.append(wordlist[index])
    return find_anagrams_recursive(wordlist, target, index + 1, result_list)

words = ['listen', 'silent', 'enlist', 'rat', 'tar', 'art']
print("Anagrams:", find_anagrams_recursive(words, 'silent'))
"""
    },
    5: {
        "name": "NumPy Array Basics, Slicing & Broadcasting",
        "slug": "numpy_basics_slicing_broadcasting",
        "code": """# Experiment 5: NumPy Array Basics, Slicing & Broadcasting
import numpy as np

arr1 = np.array([6, 7.5, 8, 0, 1])
print(arr1, arr1.dtype, arr1.shape, arr1.ndim)

a = np.array([[1, 2, 3], [4, 5, 6]], dtype=np.float32)
print(np.eye(3))
print(np.zeros((2, 3)))
print(np.ones((2, 3)))

# Views vs Copies
arr4 = np.arange(10)
arr4[5:8] = 90
print(arr4)

# 2D & 3D Indexing
arr2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(arr2d[0:3, 2:])
print(arr2d[1, 1:])

# Stacking & Concatenation
arrA = np.ones((2, 3))
arrB = np.zeros((4, 3))
print(np.concatenate([arrA, arrB], axis=0))

v1 = np.array([[1, 2, 3, 4], [10, 11, 12, 13]])
v2 = np.array([5, 6, 7, 8])
print(np.vstack([v1, v2]))

h1 = np.ones((2, 4))
h2 = np.zeros((2, 2))
print(np.hstack([h1, h2]))

# Border & Center Matrix Pattern
output = np.ones((5, 5))
z = np.zeros((3, 3))
z[1, 1] = 9
output[1:-1, 1:-1] = z
print(output)

# Reshaping, Transpose & Broadcasting
arr11 = np.arange(10).reshape(5, 2)
print(arr11.transpose((1, 0)))

arr12 = np.array([[1], [2], [3]])
arr14 = np.array([4, 5, 6])
print(arr12 * arr14)
"""
    },
    6: {
        "name": "NumPy Random Sampling, Statistics & Missing Values",
        "slug": "numpy_random_stats_missing",
        "code": """# Experiment 6: NumPy Random Sampling, Statistics & Missing Values
import numpy as np

np.random.seed(101)
print("Random ints:", np.random.randint(0, 100, 10))

f1 = np.random.uniform(5, 10, size=(6,))
print("Uniform:", f1)
print("Floor:", np.floor(f1))
print("As int:", f1.astype(int))

b2 = np.random.randn(10)
print("Standard normal:", b2)

# Descriptive Statistics & Percentiles
arr2 = np.arange(1, 20)
print("Sum:", arr2.sum(), "Cumsum:", np.cumsum(arr2))
print("Min:", arr2.min(), "Max:", arr2.max(), "Argmin:", arr2.argmin(), "Argmax:", arr2.argmax())
print("Mean:", arr2.mean(), "Median:", np.median(arr2), "Var:", np.var(arr2), "Std:", np.std(arr2))
print("10th & 70th percentiles:", np.percentile(arr2, [10, 70]))

# 2D Axis Stats & ndenumerate
A = np.array([[1, 2, 3, 0], [5, 6, 7, 22], [10, 11, 1, 13], [14, 15, 16, 3]])
print("Col min:", np.amin(A, axis=0), "Row min:", np.amin(A, axis=1))
for index, value in np.ndenumerate(A):
    print(index, value)

# Conditional Replacement & Missing Values (NaN / Inf)
ar = np.arange(1, 20)
print(np.where(ar % 2 == 0, 0, ar))

p2 = np.arange(0, 100, 10)
np.put(p2, [0, 3, 5], [33, 55, 99])
print(p2)

a_nan = np.array([10, np.nan, 20, 30, 60, np.nan, 90, np.inf])
print("Is NaN:", np.isnan(a_nan))
print("Is Inf:", np.isinf(a_nan))
print("NaN indices:", np.where(np.isnan(a_nan)))
a_nan[np.isnan(a_nan)] = 99
print("Replaced NaN:", a_nan, "Any NaN left?", np.isnan(a_nan).any())
"""
    },
    7: {
        "name": "NumPy Linear Algebra, SVD & Eigen Decomposition",
        "slug": "numpy_linear_algebra_svd",
        "code": """# Experiment 7: NumPy Linear Algebra, SVD & Eigen Decomposition
import numpy as np

np.random.seed(42)
arr = np.random.rand(5, 5)

# Singular Value Decomposition (SVD)
u, s, v = np.linalg.svd(arr)
print("U shape:", u.shape, "Singular values:", s, "Vt shape:", v.shape)

# Eigenvalues & Eigenvectors
w, vec = np.linalg.eig(arr)
print("Eigenvalues:", w)
print("Eigenvectors:\n", vec)

# Trace & Determinant
print("Trace:", np.trace(arr))
print("Determinant:", np.linalg.det(arr))

# Inverse & Pseudoinverse
inv_arr = np.linalg.inv(arr)
pinv_arr = np.linalg.pinv(arr)
print("Inverse:\n", inv_arr)

# Solving Linear Systems (Ax = y) & Least Squares
y = [1, 2, 3, 4, 5]
print("Exact solve:", np.linalg.solve(arr, y))
solution, residuals, rank, singular = np.linalg.lstsq(arr, y, rcond=None)
print("Lstsq solution:", solution, "Rank:", rank)

# Array Memory Inspection
sample = np.array([[1, 2, 3], [4, 5, 6]], dtype=np.int64)
print("dtype:", sample.dtype, "shape:", sample.shape, "nbytes:", sample.nbytes)
"""
    },
    8: {
        "name": "NumPy Comprehensive Lab Assignment (Q1 - Q10)",
        "slug": "numpy_comprehensive_assignment",
        "code": """# Experiment 8: NumPy Comprehensive Lab Assignment (Q1 - Q10)
import numpy as np

# Q1: Array Creation, Reshaping and Indexing
arr1 = np.arange(0, 60)
arr2 = arr1.reshape(6, 10)
arr3 = arr2.reshape(3, 4, 5)
arr2[1, 4] = -25  # Shared memory view updates arr1 and arr3
print("First two rows:\n", arr2[0:2, :])
print("Last three cols:\n", arr2[:, -3:])
print("Bottom-right 3x4:\n", arr2[-3:, -4:])
print("Every second col:\n", arr2[:, 1::2])
print("Reversed rows & cols:\n", arr2[-1::-1, -1::-1])

# Q2: Aggregation and Axis Operations
mat1 = np.arange(1, 25).reshape(4, 6)
print("Total sum:", mat1.sum(), "Row sum:", np.sum(mat1, axis=1), "Col sum:", np.sum(mat1, axis=0))
arr_3d = np.arange(1, 25).reshape(2, 3, 4)
print("3D sum axis 0 shape:", np.sum(arr_3d, axis=0).shape)

# Q3: Broadcasting with Vectors and Matrices
x = np.arange(1, 9)
A = x + x.reshape(8, 1)
B = x.reshape(8, 1) * x
y = np.array([10, 20, 30, 40, 50, 60, 70, 80])
print("Add to rows:\n", A + y)
print("Subtract from cols:\n", A - y.reshape(8, 1))

# Q4 & Q5: Standardization and Min-Max Normalization
data = np.random.randint(10, 101, size=(20, 5))
data_mean = np.mean(data, axis=0)
data_std = np.std(data, axis=0)
normalized = (data - data_mean) / data_std
minmax = (data - np.min(data, axis=0)) / (np.max(data, axis=0) - np.min(data, axis=0))

# Q6: Boolean Indexing and Conditional Selection
scores = np.random.randint(0, 100, size=30)
scores[scores < 40] = 0
binary_scores = np.where(scores >= 75, 1, 0)
top5_indices = scores.argsort()[-5:]

# Q7 & Q8: Matrix Operations & Solving Linear Systems
matrix_A = np.random.randint(1, 50, size=(4, 4))
x_true = np.random.randint(1, 50, size=(4, 1))
vector_b = np.matmul(matrix_A, x_true)
sol1 = np.linalg.solve(matrix_A, vector_b)
sol2 = np.matmul(np.linalg.inv(matrix_A), vector_b)
print("Solutions match:", np.allclose(sol1, sol2))

# Q9: Vectorized Vandermonde Matrix & Polynomial Evaluation
xv = np.arange(1, 11)
vandermonde = xv[:, np.newaxis] ** np.array([0, 1, 2, 3, 4])
coeff = np.array([1, 2, 3, 4, 5])
print("Polynomial values:", np.dot(vandermonde, coeff))

# Q10: Covariance, Correlation & Extreme Indices
normalized[(normalized > 2) | (normalized < -2)] = 0
print("Covariance:\n", np.cov(data, rowvar=False))
print("Correlation:\n", np.corrcoef(data, rowvar=False))
print("Max index:", np.unravel_index(np.argmax(data), data.shape))
print("Min index:", np.unravel_index(np.argmin(data), data.shape))
"""
    },
    9: {
        "name": "Pandas DataFrames, Cleaning & Grouping",
        "slug": "pandas_dataframes_grouping",
        "code": """# Experiment 9: Pandas DataFrames, Cleaning & Grouping
import pandas as pd
import numpy as np

# Creating Series & DataFrames
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'Department': ['AI', 'DS', 'AI', 'ML', 'DS'],
    'Score': [88, 92, np.nan, 79, 95],
    'Hours': [12, 15, 10, 8, 16]
}
df = pd.DataFrame(data)
print(df.info())
print(df.describe())

# Handling Missing Values & Feature Engineering
df['Score'] = df['Score'].fillna(df['Score'].median())
df['Efficiency'] = (df['Score'] / df['Hours']).round(2)

# Filtering & GroupBy Aggregations
high_scorers = df[df['Score'] >= 85]
dept_summary = df.groupby('Department').agg(
    avg_score=('Score', 'mean'),
    max_hours=('Hours', 'max'),
    count=('Name', 'count')
)
print(dept_summary)
"""
    },
    10: {
        "name": "Matplotlib Plots & Financial Time-Series (NIFTY 50)",
        "slug": "matplotlib_plots_yfinance",
        "code": """# Experiment 10: Matplotlib Plots & Financial Time-Series (NIFTY 50)
import matplotlib.pyplot as plt
import numpy as np
import yfinance as yf

np.random.seed(13)
x = np.random.randint(1, 101, 200)
y = np.random.randint(1, 101, 200)
t = np.arange(20)

# 1. Histogram
plt.figure()
plt.hist(x, bins=35)
plt.title('Histogram')
plt.show()

# 2. fill_between & fill_betweenx
plt.figure()
plt.fill_between(t, x[:20], y[:20], alpha=0.5)
plt.plot(t, x[:20], label='x')
plt.plot(t, y[:20], label='y')
plt.title('fill_between')
plt.legend()
plt.show()

# 3. Polygon Fill
plt.figure()
plt.fill([1, 5, 8, 4], [1, 1, 5, 7], color='orange', alpha=0.6)
plt.title('fill (polygon)')
plt.show()

# 4. Violin Plot, Errorbar & 2D Histogram
plt.figure()
plt.violinplot([x, y], showmedians=True)
plt.title('Violin Plot')
plt.show()

plt.figure()
plt.errorbar(np.arange(10), x[:10], yerr=y[:10] / 10, fmt='o-', capsize=4)
plt.title('Error Bar')
plt.show()

plt.figure()
plt.hist2d(x, y, bins=10)
plt.colorbar(label='Count')
plt.title('hist2d')
plt.show()

# 5. NIFTY 50 Prime-Day Buy/Sell Signals
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

df = yf.Ticker('^NSEI').history(period='3mo').tail(50)
buy_days = [d - 1 for d in range(3, len(df)) if is_prime(d)]
sell_days = [d for d in range(3, len(df)) if is_prime(d)]

plt.figure(figsize=(14, 7))
plt.plot(df.index, df['Close'], color='blue', label='NIFTY 50 Close')
plt.scatter(df.iloc[buy_days].index, df.iloc[buy_days]['Close'], marker='^', color='green', s=120, label='Buy')
plt.scatter(df.iloc[sell_days].index, df.iloc[sell_days]['Close'], marker='v', color='red', s=120, label='Sell')
plt.title('NIFTY 50 - Prime-Day Buy/Sell Signals')
plt.xlabel('Date')
plt.ylabel('Closing Price')
plt.grid(True)
plt.legend()
plt.show()
"""
    },
    11: {
        "name": "Ridge Regression Capstone (From Scratch in NumPy)",
        "slug": "ridge_regression_capstone",
        "code": """# Experiment 11: Ridge Regression Capstone (Closed-Form Normal Equation)
import numpy as np

rng = np.random.default_rng(42)
n_samples, n_features = 100, 3
X = rng.normal(0, 1, size=(n_samples, n_features))
true_weights = np.array([3.5, -2.0, 1.2])
y = X @ true_weights + rng.normal(0, 0.5, size=n_samples)

# Add bias column of ones
X_b = np.column_stack([np.ones(n_samples), X])

# Closed-form Ridge Regression: w = (X^T X + lambda * I)^(-1) X^T y
lam = 1.0
I = np.eye(X_b.shape[1])
I[0, 0] = 0.0  # Do not penalize intercept
weights = np.linalg.solve(X_b.T @ X_b + lam * I, X_b.T @ y)

y_pred = X_b @ weights
mse = np.mean((y - y_pred) ** 2)
r2 = 1.0 - np.sum((y - y_pred) ** 2) / np.sum((y - np.mean(y)) ** 2)

print("Estimated Weights (bias, w1, w2, w3):", np.round(weights, 4))
print(f"MSE: {mse:.4f} | R^2: {r2:.4f}")
"""
    }
}
