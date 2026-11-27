# Mini Business Inventory and Sales Record

A command-line Python program for a small retail shop. It stores product details for three products, validates user input, calculates stock values, records a sale, and prints a formatted business summary.

## Purpose

Built for Assignment 2 to demonstrate:
Designing data structures (list of dictionaries)
Input validation and safe type conversion
Stock and inventory value calculations
Updating stock after a sale with a stock-availability check
Data type inspection
Clean f-string report output

## Data structures used

Each product is a dictionary stored in a `products` list:

name— `str` — "Rice"
price — `float` — 120.50
quantity — `int` — 30
category— `str` — "Grains"
available — `bool` — True
Other key values:
products — `list[dict]` — stores all three products
total_inventory — `float` — combined inventory value
low_stock — `list[str]` — names of products with fewer than five units

## Why input() returns a string

`input()` always returns a `str` because the program cannot know in advance what the user will type — it could be a number, a word, or anything else. To do numeric work (multiply price × quantity, compare stock against a sale) the values must be converted with `float()` or `int()`. Wrapping those conversions in `try/except` prevents the program from crashing if the user types something that isn't a number.

## Validation logic
Price converted with `float()`; re-prompts if negative or non-numeric.
Quantity converted with `int()`; re-prompts if negative or non-numeric.
Product selection must be an integer between 1 and 3.
Sale quantity must be an integer, non-negative, and not greater than available stock.