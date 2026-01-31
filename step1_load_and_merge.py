"""
Food Delivery Dataset Merger
Combines orders.csv, users.json, and restaurants.sql into a final dataset
"""

import pandas as pd
import sqlite3
import os

print("=" * 60)
print("FOOD DELIVERY DATA INTEGRATION PIPELINE")
print("=" * 60)

# ========================================
# STEP 1: Load orders.csv (Transactional Data)
# ========================================
print("\n📂 STEP 1: Loading orders.csv...")
orders = pd.read_csv(r"c:\Users\nskon\Downloads\orders.csv")
print(f"✅ Loaded {len(orders)} orders")
print("\nOrders Data Preview:")
print(orders.head())
print(f"\nColumns: {list(orders.columns)}")

# ========================================
# STEP 2: Load users.json (User Master Data)
# ========================================
print("\n" + "=" * 60)
print("📂 STEP 2: Loading users.json...")
users = pd.read_json(r"c:\Users\nskon\Downloads\users.json")
print(f"✅ Loaded {len(users)} users")
print("\nUsers Data Preview:")
print(users.head())
print(f"\nColumns: {list(users.columns)}")

# ========================================
# STEP 3: Load restaurants.sql (Restaurant Master Data)
# ========================================
print("\n" + "=" * 60)
print("📂 STEP 3: Loading restaurants.sql...")

# Create SQLite database and execute SQL script
conn = sqlite3.connect("restaurants.db")
cursor = conn.cursor()

with open(r"c:\Users\nskon\Downloads\restaurants.sql", "r", encoding="utf-8") as f:
    sql_script = f.read()

cursor.executescript(sql_script)
restaurants = pd.read_sql("SELECT * FROM restaurants", conn)
conn.close()

print(f"✅ Loaded {len(restaurants)} restaurants")
print("\nRestaurants Data Preview:")
print(restaurants.head())
print(f"\nColumns: {list(restaurants.columns)}")

# ========================================
# STEP 4: Merge the Data (LEFT JOIN)
# ========================================
print("\n" + "=" * 60)
print("🔗 STEP 4: Merging the datasets...")

# Join 1: Orders + Users
print("\n  Join 1: Orders ← Users (on user_id)")
orders_users = pd.merge(
    orders,
    users,
    on="user_id",
    how="left"
)
print(f"  ✅ Result: {len(orders_users)} rows, {len(orders_users.columns)} columns")

# Join 2: Add Restaurants
print("\n  Join 2: Orders+Users ← Restaurants (on restaurant_id)")
final_df = pd.merge(
    orders_users,
    restaurants,
    on="restaurant_id",
    how="left"
)
print(f"  ✅ Result: {len(final_df)} rows, {len(final_df.columns)} columns")

# ========================================
# STEP 5: Create Final Dataset
# ========================================
print("\n" + "=" * 60)
print("💾 STEP 5: Saving final dataset...")
final_df.to_csv("final_food_delivery_dataset.csv", index=False)
print("✅ Successfully created: final_food_delivery_dataset.csv")

# Display final dataset info
print("\n" + "=" * 60)
print("📊 FINAL DATASET SUMMARY")
print("=" * 60)
print(f"\nTotal Records: {len(final_df)}")
print(f"Total Columns: {len(final_df.columns)}")
print(f"\nColumns in Final Dataset:")
for i, col in enumerate(final_df.columns, 1):
    print(f"  {i:2d}. {col}")

print("\n📌 First 5 rows of final dataset:")
print(final_df.head())

print("\n📌 Data types:")
print(final_df.dtypes)

print("\n📌 Missing values check:")
print(final_df.isnull().sum())

print("\n" + "=" * 60)
print("✅ DATA INTEGRATION COMPLETE!")
print("📁 Output: final_food_delivery_dataset.csv")
print("=" * 60)
