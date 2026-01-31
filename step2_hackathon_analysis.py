"""
Food Delivery Hackathon Analysis
Answers to all hackathon questions using final_food_delivery_dataset.csv
"""

import pandas as pd
import warnings
warnings.filterwarnings('ignore')

print("=" * 70)
print("FOOD DELIVERY HACKATHON - DATA ANALYSIS")
print("=" * 70)

# Load the final dataset
print("\n📂 Loading final dataset...")
final_df = pd.read_csv("final_food_delivery_dataset.csv")
print(f"✅ Loaded {len(final_df)} records with {len(final_df.columns)} columns")

# Convert order_date to datetime
final_df['order_date'] = pd.to_datetime(final_df['order_date'])

# Use restaurant_name_y (from restaurants table) as the authoritative restaurant name
final_df['restaurant_name'] = final_df['restaurant_name_y']

print("\n" + "=" * 70)
print("HACKATHON QUESTIONS & ANSWERS")
print("=" * 70)

# ============================================================================
# Question 1: City with highest Gold member revenue
# ============================================================================
print("\n1️⃣  CITY WITH HIGHEST GOLD MEMBER REVENUE")
print("-" * 70)
gold_revenue = final_df[final_df['membership'] == "Gold"].groupby("city")['total_amount'].sum()
city_highest_gold = gold_revenue.idxmax()
revenue_amount = gold_revenue.max()
print(f"Answer: {city_highest_gold}")
print(f"Revenue: ₹{revenue_amount:,.2f}")
print(f"\nAll cities (Gold members only):")
print(gold_revenue.sort_values(ascending=False))

# ============================================================================
# Question 2: Cuisine with highest average order value
# ============================================================================
print("\n\n2️⃣  CUISINE WITH HIGHEST AVERAGE ORDER VALUE")
print("-" * 70)
cuisine_avg = final_df.groupby("cuisine")['total_amount'].mean()
cuisine_highest_aov = cuisine_avg.idxmax()
aov_value = cuisine_avg.max()
print(f"Answer: {cuisine_highest_aov}")
print(f"Average Order Value: ₹{aov_value:,.2f}")
print(f"\nAll cuisines:")
print(cuisine_avg.sort_values(ascending=False))

# ============================================================================
# Question 3: Users with total orders > ₹1000
# ============================================================================
print("\n\n3️⃣  NUMBER OF USERS WITH TOTAL ORDERS > ₹1000")
print("-" * 70)
user_totals = final_df.groupby("user_id")['total_amount'].sum()
count_users_above_1000 = (user_totals > 1000).sum()
print(f"Answer: {count_users_above_1000} users")
print(f"\nTotal users: {final_df['user_id'].nunique()}")
print(f"Users with orders > ₹1000: {count_users_above_1000}")
print(f"Percentage: {(count_users_above_1000 / final_df['user_id'].nunique() * 100):.2f}%")

# ============================================================================
# Question 4: Rating range generating highest revenue
# ============================================================================
print("\n\n4️⃣  RATING RANGE GENERATING HIGHEST REVENUE")
print("-" * 70)
bins = [3.0, 3.5, 4.0, 4.5, 5.0]
labels = ["3.0–3.5", "3.6–4.0", "4.1–4.5", "4.6–5.0"]

final_df['rating_range'] = pd.cut(final_df['rating'], bins=bins, labels=labels, include_lowest=True)
rating_revenue = final_df.groupby("rating_range", observed=True)['total_amount'].sum()
rating_highest = rating_revenue.idxmax()
rating_revenue_amount = rating_revenue.max()
print(f"Answer: {rating_highest}")
print(f"Revenue: ₹{rating_revenue_amount:,.2f}")
print(f"\nAll rating ranges:")
print(rating_revenue.sort_values(ascending=False))

# ============================================================================
# Question 5: Gold members – highest AOV city
# ============================================================================
print("\n\n5️⃣  GOLD MEMBERS - CITY WITH HIGHEST AVERAGE ORDER VALUE")
print("-" * 70)
gold_aov = final_df[final_df['membership'] == "Gold"].groupby("city")['total_amount'].mean()
city_highest_gold_aov = gold_aov.idxmax()
gold_aov_value = gold_aov.max()
print(f"Answer: {city_highest_gold_aov}")
print(f"Average Order Value: ₹{gold_aov_value:,.2f}")
print(f"\nAll cities (Gold members only):")
print(gold_aov.sort_values(ascending=False))

# ============================================================================
# Question 6: Cuisine with lowest restaurants but strong revenue
# ============================================================================
print("\n\n6️⃣  CUISINE WITH LOWEST RESTAURANTS BUT STRONG REVENUE")
print("-" * 70)
restaurant_counts = final_df.groupby("cuisine")['restaurant_id'].nunique()
revenue = final_df.groupby("cuisine")['total_amount'].sum()

# Combine and analyze
cuisine_analysis = pd.DataFrame({
    'restaurant_count': restaurant_counts,
    'total_revenue': revenue,
    'revenue_per_restaurant': revenue / restaurant_counts
})
cuisine_analysis = cuisine_analysis.sort_values('restaurant_count')

print("Cuisines with lowest restaurant counts:")
print(cuisine_analysis.head(10))
print(f"\nLowest count cuisine: {cuisine_analysis.index[0]}")
print(f"Restaurants: {cuisine_analysis.iloc[0]['restaurant_count']:.0f}")
print(f"Revenue: ₹{cuisine_analysis.iloc[0]['total_revenue']:,.2f}")

# ============================================================================
# Question 7: Percentage of orders by Gold members
# ============================================================================
print("\n\n7️⃣  PERCENTAGE OF ORDERS BY GOLD MEMBERS")
print("-" * 70)
total_orders = final_df.shape[0]
gold_orders = final_df[final_df['membership'] == "Gold"].shape[0]
gold_pct = (gold_orders / total_orders) * 100
print(f"Answer: {round(gold_pct)}%")
print(f"\nTotal Orders: {total_orders}")
print(f"Gold Member Orders: {gold_orders}")
print(f"Regular Member Orders: {total_orders - gold_orders}")
print(f"Exact Percentage: {gold_pct:.2f}%")

# ============================================================================
# Question 8: Highest AOV restaurant with <20 orders
# ============================================================================
print("\n\n8️⃣  HIGHEST AOV RESTAURANT WITH < 20 ORDERS")
print("-" * 70)
stats = final_df.groupby("restaurant_name").agg(
    avg_order=('total_amount', 'mean'),
    total_orders=('order_id', 'count')
)

low_order_restaurants = stats[stats['total_orders'] < 20].sort_values(
    by='avg_order', ascending=False
)

if len(low_order_restaurants) > 0:
    top_restaurant = low_order_restaurants.index[0]
    print(f"Answer: {top_restaurant}")
    print(f"Average Order Value: ₹{low_order_restaurants.iloc[0]['avg_order']:,.2f}")
    print(f"Total Orders: {low_order_restaurants.iloc[0]['total_orders']:.0f}")
    print(f"\nTop 5 restaurants with < 20 orders:")
    print(low_order_restaurants.head())
else:
    print("No restaurants with < 20 orders found")

# ============================================================================
# Question 9: Highest revenue combination (membership + cuisine)
# ============================================================================
print("\n\n9️⃣  HIGHEST REVENUE COMBINATION (MEMBERSHIP + CUISINE)")
print("-" * 70)
combo_revenue = final_df.groupby(['membership', 'cuisine'])['total_amount'].sum()
highest_combo = combo_revenue.idxmax()
combo_revenue_amount = combo_revenue.max()
print(f"Answer: {highest_combo}")
print(f"Revenue: ₹{combo_revenue_amount:,.2f}")
print(f"\nTop 10 combinations:")
print(combo_revenue.sort_values(ascending=False).head(10))

# ============================================================================
# Question 10: Highest revenue quarter
# ============================================================================
print("\n\n🔟  HIGHEST REVENUE QUARTER")
print("-" * 70)
final_df['quarter'] = final_df['order_date'].dt.to_period("Q")
quarter_revenue = final_df.groupby("quarter")['total_amount'].sum()
highest_quarter = quarter_revenue.idxmax()
quarter_revenue_amount = quarter_revenue.max()
print(f"Answer: {highest_quarter}")
print(f"Revenue: ₹{quarter_revenue_amount:,.2f}")
print(f"\nAll quarters:")
print(quarter_revenue.sort_values(ascending=False))

# ============================================================================
# Summary Report
# ============================================================================
print("\n" + "=" * 70)
print("📊 ANALYSIS SUMMARY REPORT")
print("=" * 70)
print(f"""
Dataset Statistics:
  • Total Orders: {len(final_df):,}
  • Total Users: {final_df['user_id'].nunique():,}
  • Total Restaurants: {final_df['restaurant_id'].nunique():,}
  • Total Cities: {final_df['city'].nunique()}
  • Total Cuisines: {final_df['cuisine'].nunique()}
  • Date Range: {final_df['order_date'].min().date()} to {final_df['order_date'].max().date()}
  • Total Revenue: ₹{final_df['total_amount'].sum():,.2f}
  • Average Order Value: ₹{final_df['total_amount'].mean():.2f}
  • Gold Members: {(final_df['membership']=='Gold').sum()} orders ({gold_pct:.1f}%)
  • Regular Members: {(final_df['membership']=='Regular').sum()} orders ({100-gold_pct:.1f}%)
""")

print("=" * 70)
print("✅ ANALYSIS COMPLETE!")
print("=" * 70)
