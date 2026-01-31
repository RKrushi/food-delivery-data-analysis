"""
QUICK REFERENCE: Individual Analysis Code Snippets
Use these code snippets for quick analysis of the final dataset
"""

import pandas as pd

# Load the final dataset
final_df = pd.read_csv("final_food_delivery_dataset.csv")
final_df['order_date'] = pd.to_datetime(final_df['order_date'])
final_df['restaurant_name'] = final_df['restaurant_name_y']  # Use the restaurant table name

print("=" * 70)
print("INDIVIDUAL CODE SNIPPETS FOR EACH QUESTION")
print("=" * 70)

# ============================================================================
print("\n1️⃣  City with highest Gold member revenue")
print("-" * 70)
print("CODE:")
print("""
result = final_df[final_df['membership']=="Gold"] \\
    .groupby("city")['total_amount'] \\
    .sum().idxmax()
print(result)
""")
result = final_df[final_df['membership']=="Gold"] \
    .groupby("city")['total_amount'] \
    .sum().idxmax()
print(f"ANSWER: {result}")

# ============================================================================
print("\n\n2️⃣  Cuisine with highest average order value")
print("-" * 70)
print("CODE:")
print("""
result = final_df.groupby("cuisine")['total_amount'].mean().idxmax()
print(result)
""")
result = final_df.groupby("cuisine")['total_amount'].mean().idxmax()
print(f"ANSWER: {result}")

# ============================================================================
print("\n\n3️⃣  Users with total orders > ₹1000")
print("-" * 70)
print("CODE:")
print("""
count = (
    final_df.groupby("user_id")['total_amount']
    .sum()
    .gt(1000)
    .sum()
)
print(count)
""")
count = (
    final_df.groupby("user_id")['total_amount']
    .sum()
    .gt(1000)
    .sum()
)
print(f"ANSWER: {count}")

# ============================================================================
print("\n\n4️⃣  Rating range generating highest revenue")
print("-" * 70)
print("CODE:")
print("""
bins = [3.0, 3.5, 4.0, 4.5, 5.0]
labels = ["3.0–3.5", "3.6–4.0", "4.1–4.5", "4.6–5.0"]

final_df['rating_range'] = pd.cut(final_df['rating'], bins=bins, labels=labels)
result = final_df.groupby("rating_range", observed=True)['total_amount'].sum().idxmax()
print(result)
""")
bins = [3.0, 3.5, 4.0, 4.5, 5.0]
labels = ["3.0–3.5", "3.6–4.0", "4.1–4.5", "4.6–5.0"]
final_df['rating_range'] = pd.cut(final_df['rating'], bins=bins, labels=labels)
result = final_df.groupby("rating_range", observed=True)['total_amount'].sum().idxmax()
print(f"ANSWER: {result}")

# ============================================================================
print("\n\n5️⃣  Gold members – highest AOV city")
print("-" * 70)
print("CODE:")
print("""
result = final_df[final_df['membership']=="Gold"] \\
    .groupby("city")['total_amount'] \\
    .mean().idxmax()
print(result)
""")
result = final_df[final_df['membership']=="Gold"] \
    .groupby("city")['total_amount'] \
    .mean().idxmax()
print(f"ANSWER: {result}")

# ============================================================================
print("\n\n6️⃣  Cuisine with lowest restaurants but strong revenue")
print("-" * 70)
print("CODE:")
print("""
restaurant_counts = final_df.groupby("cuisine")['restaurant_id'].nunique()
revenue = final_df.groupby("cuisine")['total_amount'].sum()

# Show cuisines sorted by restaurant count
print(restaurant_counts.sort_values().head())
""")
restaurant_counts = final_df.groupby("cuisine")['restaurant_id'].nunique()
revenue = final_df.groupby("cuisine")['total_amount'].sum()
print("ANSWER:")
print(restaurant_counts.sort_values().head())

# ============================================================================
print("\n\n7️⃣  Percentage of orders by Gold members")
print("-" * 70)
print("CODE:")
print("""
gold_pct = (
    final_df[final_df['membership']=="Gold"].shape[0]
    / final_df.shape[0]
) * 100
print(round(gold_pct))
""")
gold_pct = (
    final_df[final_df['membership']=="Gold"].shape[0]
    / final_df.shape[0]
) * 100
print(f"ANSWER: {round(gold_pct)}%")

# ============================================================================
print("\n\n8️⃣  Highest AOV restaurant with <20 orders")
print("-" * 70)
print("CODE:")
print("""
stats = final_df.groupby("restaurant_name").agg(
    avg_order=('total_amount', 'mean'),
    total_orders=('order_id', 'count')
)

result = stats[stats['total_orders'] < 20].sort_values(
    by='avg_order', ascending=False
).head(1)
print(result)
""")
stats = final_df.groupby("restaurant_name").agg(
    avg_order=('total_amount', 'mean'),
    total_orders=('order_id', 'count')
)
result = stats[stats['total_orders'] < 20].sort_values(
    by='avg_order', ascending=False
).head(1)
print("ANSWER:")
print(result)

# ============================================================================
print("\n\n9️⃣  Highest revenue combination")
print("-" * 70)
print("CODE:")
print("""
result = final_df.groupby(['membership', 'cuisine'])['total_amount'] \\
    .sum().idxmax()
print(result)
""")
result = final_df.groupby(['membership', 'cuisine'])['total_amount'] \
    .sum().idxmax()
print(f"ANSWER: {result}")

# ============================================================================
print("\n\n🔟  Highest revenue quarter")
print("-" * 70)
print("CODE:")
print("""
final_df['order_date'] = pd.to_datetime(final_df['order_date'])
final_df['quarter'] = final_df['order_date'].dt.to_period("Q")
result = final_df.groupby("quarter")['total_amount'].sum().idxmax()
print(result)
""")
final_df['quarter'] = final_df['order_date'].dt.to_period("Q")
result = final_df.groupby("quarter")['total_amount'].sum().idxmax()
print(f"ANSWER: {result}")

print("\n" + "=" * 70)
print("✅ ALL CODE SNIPPETS EXECUTED SUCCESSFULLY")
print("=" * 70)
