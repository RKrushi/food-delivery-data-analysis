"""
FOOD DELIVERY HACKATHON - NUMERICAL ANSWERS
Questions with numerical answers
"""

import pandas as pd
import warnings
warnings.filterwarnings('ignore')

# Load the final dataset
final_df = pd.read_csv("final_food_delivery_dataset.csv")
final_df['order_date'] = pd.to_datetime(final_df['order_date'], dayfirst=True)

print("=" * 80)
print("FOOD DELIVERY HACKATHON - NUMERICAL ANSWERS")
print("=" * 80)
print(f"\nDataset: {len(final_df)} orders | {final_df['user_id'].nunique()} users | {final_df['restaurant_id'].nunique()} restaurants\n")

# ============================================================================
# Q1: How many total orders were placed by users with Gold membership?
# ============================================================================
print("Q1. How many total orders were placed by users with Gold membership?")
print("-" * 80)
gold_orders = len(final_df[final_df['membership'] == "Gold"])
print(f"Gold membership orders: {gold_orders}")
print(f"\n✅ ANSWER: {gold_orders}\n")

# ============================================================================
# Q2: What is the total revenue (rounded to nearest integer) from Hyderabad?
# ============================================================================
print("Q2. What is the total revenue (rounded to nearest integer) generated from orders placed in Hyderabad city?")
print("-" * 80)
hyderabad_revenue = final_df[final_df['city'] == "Hyderabad"]['total_amount'].sum()
hyderabad_revenue_rounded = round(hyderabad_revenue)
print(f"Hyderabad total revenue: ₹{hyderabad_revenue:,.2f}")
print(f"Rounded to nearest integer: ₹{hyderabad_revenue_rounded:,}")
print(f"\n✅ ANSWER: {hyderabad_revenue_rounded}\n")

# ============================================================================
# Q3: How many distinct users placed at least one order?
# ============================================================================
print("Q3. How many distinct users placed at least one order?")
print("-" * 80)
distinct_users = final_df['user_id'].nunique()
print(f"Distinct users: {distinct_users}")
print(f"\n✅ ANSWER: {distinct_users}\n")

# ============================================================================
# Q4: What is the average order value (rounded to 2 decimals) for Gold members?
# ============================================================================
print("Q4. What is the average order value (rounded to 2 decimals) for Gold members?")
print("-" * 80)
gold_aov = final_df[final_df['membership'] == "Gold"]['total_amount'].mean()
gold_aov_rounded = round(gold_aov, 2)
print(f"Gold members average order value: ₹{gold_aov:.10f}")
print(f"Rounded to 2 decimals: ₹{gold_aov_rounded}")
print(f"\n✅ ANSWER: {gold_aov_rounded}\n")

# ============================================================================
# Q5: How many orders were placed for restaurants with rating ≥ 4.5?
# ============================================================================
print("Q5. How many orders were placed for restaurants with rating ≥ 4.5?")
print("-" * 80)
high_rating_orders = len(final_df[final_df['rating'] >= 4.5])
print(f"Orders with rating ≥ 4.5: {high_rating_orders}")
print(f"\n✅ ANSWER: {high_rating_orders}\n")

# ============================================================================
# Q6: How many orders were placed in the top revenue city among Gold members only?
# ============================================================================
print("Q6. How many orders were placed in the top revenue city among Gold members only?")
print("-" * 80)
# Find top revenue city for Gold members
gold_revenue_by_city = final_df[final_df['membership'] == "Gold"].groupby("city")['total_amount'].sum()
top_city = gold_revenue_by_city.idxmax()
top_city_revenue = gold_revenue_by_city.max()

print(f"Gold member revenue by city:")
print(gold_revenue_by_city.sort_values(ascending=False))
print(f"\nTop revenue city: {top_city} (₹{top_city_revenue:,.2f})")

# Count orders in that city for Gold members only
orders_in_top_city = len(final_df[(final_df['membership'] == "Gold") & (final_df['city'] == top_city)])
print(f"Orders placed by Gold members in {top_city}: {orders_in_top_city}")
print(f"\n✅ ANSWER: {orders_in_top_city}\n")

# ============================================================================
# FINAL ANSWER SHEET
# ============================================================================
print("=" * 80)
print("📋 FINAL NUMERICAL ANSWER SHEET")
print("=" * 80)
print(f"""
Q1. How many total orders were placed by users with Gold membership?
    ✅ {gold_orders}

Q2. What is the total revenue (rounded to nearest integer) generated from orders placed in Hyderabad city?
    ✅ {hyderabad_revenue_rounded}

Q3. How many distinct users placed at least one order?
    ✅ {distinct_users}

Q4. What is the average order value (rounded to 2 decimals) for Gold members?
    ✅ {gold_aov_rounded}

Q5. How many orders were placed for restaurants with rating ≥ 4.5?
    ✅ {high_rating_orders}

Q6. How many orders were placed in the top revenue city among Gold members only?
    ✅ {orders_in_top_city}
""")
print("=" * 80)
print("✅ ALL NUMERICAL ANSWERS GENERATED SUCCESSFULLY!")
print("=" * 80)
