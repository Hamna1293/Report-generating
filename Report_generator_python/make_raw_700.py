#!/usr/bin/env python3
"""
make_raw_700.py
Generates Excel and CSV sales datasets with 700 messy rows for testing.
"""

import pandas as pd
import random
from datetime import datetime, timedelta

salespeople = [
    " Aisha", "Bilal ", "Celine", "Danish", "Emaan", 
    " Farah", "  Ghulam ", "Hira", " Imran ", "Javeria", " Kamran"
]

products = [
    " Pen", "Notebook ", " Pencil", "Marker", " Eraser", 
    "Highlighter ", " Stapler", " Sharpener", " File", " Paper "
]

data = []
num_rows = 700  # only 700 rows

for i in range(num_rows):
    sp = random.choice(salespeople)
    pr = random.choice(products)
    sales = random.choice([None, "", 0, random.randint(10, 1000)])
    if random.random() > 0.25:
        date = (datetime(2021,1,1) + timedelta(days=random.randint(0, 1000))).strftime("%Y-%m-%d")
    else:
        date = ""  # messy missing date
    data.append({
        "Salesperson": sp,
        "Product": pr,
        "Sales": sales,
        "Date": date
    })

df = pd.DataFrame(data)

df.to_csv("raw_700_sales.csv", index=False)
df.to_excel("raw_700_sales.xlsx", index=False)

print(f"✅ Created raw_700_sales.csv and raw_700_sales.xlsx with {num_rows} messy rows!")
