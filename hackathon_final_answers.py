"""
FOOD DELIVERY HACKATHON - FINAL ANSWERS
Answers to all multiple-choice questions
"""

import pandas as pd
import warnings
warnings.filterwarnings('ignore')

# Load the final dataset
final_df = pd.read_csv("final_food_delivery_dataset.csv")
final_df['order_date'] = pd.to_datetime(final_df['order_date'], dayfirst=True)
final_df['restaurant_name'] = final_df['restaurant_name_y']

print("=" * 80)
print("FOOD DELIVERY HACKATHON - FINAL ANSWERS")
print("=" * 80)
print(f"\nDataset: {len(final_df)} orders | {final_df['user_id'].nunique()} users | {final_df['restaurant_id'].nunique()} restaurants\n")

# ============================================================================
# Q1: Which city has the highest total revenue from Gold members?
# ============================================================================
print("Q1. Which city has the highest total revenue (total_amount) from Gold members?")
print("-" * 80)
gold_revenue = final_df[final_df['membership'] == "Gold"].groupby("city")['total_amount'].sum()
print(gold_revenue.sort_values(ascending=False))
answer_q1 = gold_revenue.idxmax()
print(f"\n✅ ANSWER: {answer_q1}\n")

# ============================================================================
# Q2: Which cuisine has the highest average order value across all orders?
# ============================================================================
print("Q2. Which cuisine has the highest average order value across all orders?")
print("-" * 80)
cuisine_aov = final_df.groupby("cuisine")['total_amount'].mean()
print(cuisine_aov.sort_values(ascending=False))
answer_q2 = cuisine_aov.idxmax()
print(f"\n✅ ANSWER: {answer_q2}\n")

# ============================================================================
# Q3: How many distinct users placed orders worth more than ₹1000 in total?
# ============================================================================
print("Q3. How many distinct users placed orders worth more than ₹1000 in total?")
print("-" * 80)
user_totals = final_df.groupby("user_id")['total_amount'].sum()
count_above_1000 = (user_totals > 1000).sum()
print(f"Total users: {final_df['user_id'].nunique()}")
print(f"Users with total orders > ₹1000: {count_above_1000}")

if count_above_1000 < 500:
    answer_q3 = "< 500"
elif count_above_1000 <= 1000:
    answer_q3 = "500 – 1000"
elif count_above_1000 <= 2000:
    answer_q3 = "1000 – 2000"
else:
    answer_q3 = "> 2000"

print(f"\n✅ ANSWER: {answer_q3}\n")

# ============================================================================
# Q4: Which restaurant rating range generated the highest total revenue?
# ============================================================================
print("Q4. Which restaurant rating range generated the highest total revenue?")
print("-" * 80)
bins = [3.0, 3.5, 4.0, 4.5, 5.0]
labels = ["3.0 – 3.5", "3.6 – 4.0", "4.1 – 4.5", "4.6 – 5.0"]

final_df['rating_range'] = pd.cut(final_df['rating'], bins=bins, labels=labels, include_lowest=True)
rating_revenue = final_df.groupby("rating_range", observed=True)['total_amount'].sum()
print(rating_revenue.sort_values(ascending=False))
answer_q4 = rating_revenue.idxmax()
print(f"\n✅ ANSWER: {answer_q4}\n")

# ============================================================================
# Q5: Among Gold members, which city has the highest average order value?
# ============================================================================
print("Q5. Among Gold members, which city has the highest average order value?")
print("-" * 80)
gold_aov_city = final_df[final_df['membership'] == "Gold"].groupby("city")['total_amount'].mean()
print(gold_aov_city.sort_values(ascending=False))
answer_q5 = gold_aov_city.idxmax()
print(f"\n✅ ANSWER: {answer_q5}\n")

# ============================================================================
# Q6: Which cuisine has the lowest number of distinct restaurants?
# ============================================================================
print("Q6. Which cuisine has the lowest number of distinct restaurants but still contributes significant revenue?")
print("-" * 80)
restaurant_counts = final_df.groupby("cuisine")['restaurant_id'].nunique()
revenue = final_df.groupby("cuisine")['total_amount'].sum()

cuisine_analysis = pd.DataFrame({
    'restaurant_count': restaurant_counts,
    'total_revenue': revenue
})
cuisine_analysis = cuisine_analysis.sort_values('restaurant_count')
print(cuisine_analysis)
answer_q6 = cuisine_analysis.index[0]
print(f"\n✅ ANSWER: {answer_q6}\n")

# ============================================================================
# Q7: What percentage of total orders were placed by Gold members?
# ============================================================================
print("Q7. What percentage of total orders were placed by Gold members?")
print("-" * 80)
total_orders = final_df.shape[0]
gold_orders = final_df[final_df['membership'] == "Gold"].shape[0]
gold_pct = (gold_orders / total_orders) * 100
print(f"Total Orders: {total_orders}")
print(f"Gold Member Orders: {gold_orders}")
print(f"Percentage: {gold_pct:.2f}%")
print(f"Rounded: {round(gold_pct)}%")
answer_q7 = f"{round(gold_pct)}%"
print(f"\n✅ ANSWER: {answer_q7}\n")

# ============================================================================
# Q8: Which restaurant has the highest AOV but less than 20 total orders?
# ============================================================================
print("Q8. Which restaurant has the highest average order value but less than 20 total orders?")
print("-" * 80)
stats = final_df.groupby("restaurant_name").agg(
    avg_order=('total_amount', 'mean'),
    total_orders=('order_id', 'count')
)

low_order_restaurants = stats[stats['total_orders'] < 20].sort_values(
    by='avg_order', ascending=False
)

print("Top 10 restaurants with < 20 orders:")
print(low_order_restaurants.head(10))
answer_q8 = low_order_restaurants.index[0]
print(f"\n✅ ANSWER: {answer_q8}\n")

# ============================================================================
# Q9: Which combination contributes the highest revenue?
# ============================================================================
print("Q9. Which combination contributes the highest revenue?")
print("-" * 80)
combo_revenue = final_df.groupby(['membership', 'cuisine'])['total_amount'].sum()

# Check only the provided options
options = {
    "Gold + Indian cuisine": combo_revenue.get(("Gold", "Indian"), 0),
    "Gold + Italian cuisine": combo_revenue.get(("Gold", "Italian"), 0),
    "Regular + Indian cuisine": combo_revenue.get(("Regular", "Indian"), 0),
    "Regular + Chinese cuisine": combo_revenue.get(("Regular", "Chinese"), 0)
}

print("Revenue for each option:")
for option, revenue in sorted(options.items(), key=lambda x: x[1], reverse=True):
    print(f"  {option}: ₹{revenue:,.2f}")

answer_q9 = max(options, key=options.get)
print(f"\n✅ ANSWER: {answer_q9}\n")

# ============================================================================
# Q10: During which quarter is the total revenue highest?
# ============================================================================
print("Q10. During which quarter of the year is the total revenue highest?")
print("-" * 80)
final_df['quarter'] = final_df['order_date'].dt.quarter
quarter_revenue = final_df.groupby("quarter")['total_amount'].sum()
print(quarter_revenue.sort_values(ascending=False))

highest_quarter = quarter_revenue.idxmax()
quarter_map = {
    1: "Q1 (Jan–Mar)",
    2: "Q2 (Apr–Jun)",
    3: "Q3 (Jul–Sep)",
    4: "Q4 (Oct–Dec)"
}
answer_q10 = quarter_map[highest_quarter]
print(f"\n✅ ANSWER: {answer_q10}\n")

# ============================================================================
# FINAL ANSWER SHEET
# ============================================================================
print("=" * 80)
print("📋 FINAL ANSWER SHEET")
print("=" * 80)
print(f"""
Q1. Which city has the highest total revenue from Gold members?
    ✅ {answer_q1}

Q2. Which cuisine has the highest average order value across all orders?
    ✅ {answer_q2}

Q3. How many distinct users placed orders worth more than ₹1000 in total?
    ✅ {answer_q3}

Q4. Which restaurant rating range generated the highest total revenue?
    ✅ {answer_q4}

Q5. Among Gold members, which city has the highest average order value?
    ✅ {answer_q5}

Q6. Which cuisine has the lowest number of distinct restaurants but still contributes significant revenue?
    ✅ {answer_q6}

Q7. What percentage of total orders were placed by Gold members?
    ✅ {answer_q7}

Q8. Which restaurant has the highest average order value but less than 20 total orders?
    ✅ {answer_q8}

Q9. Which combination contributes the highest revenue?
    ✅ {answer_q9}

Q10. During which quarter of the year is the total revenue highest?
    ✅ {answer_q10}
""")
print("=" * 80)
print("✅ ALL ANSWERS GENERATED SUCCESSFULLY!")
print("=" * 80)
