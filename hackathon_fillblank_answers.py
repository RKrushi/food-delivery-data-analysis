"""
FOOD DELIVERY HACKATHON - FILL IN THE BLANK ANSWERS
Questions about the data merging process
"""

import pandas as pd
import warnings
warnings.filterwarnings('ignore')

# Load the final dataset
final_df = pd.read_csv("final_food_delivery_dataset.csv")

print("=" * 80)
print("FOOD DELIVERY HACKATHON - FILL IN THE BLANK ANSWERS")
print("=" * 80)

# ============================================================================
# Q1: The column used to join orders.csv and users.json
# ============================================================================
print("\nQ1. The column used to join orders.csv and users.json is __________.")
print("-" * 80)
print("Analysis: Both files contain user_id as the common key")
answer_q1 = "user_id"
print(f"✅ ANSWER: {answer_q1}\n")

# ============================================================================
# Q2: Dataset containing cuisine and rating information format
# ============================================================================
print("Q2. The dataset containing cuisine and rating information is stored in __________ format.")
print("-" * 80)
print("Analysis: restaurants.sql contains cuisine and rating columns")
answer_q2 = "SQL"
print(f"✅ ANSWER: {answer_q2}\n")

# ============================================================================
# Q3: Total number of rows in final merged dataset
# ============================================================================
print("Q3. The total number of rows in the final merged dataset is __________.")
print("-" * 80)
total_rows = len(final_df)
print(f"Total rows in final_food_delivery_dataset.csv: {total_rows}")
answer_q3 = str(total_rows)
print(f"✅ ANSWER: {answer_q3}\n")

# ============================================================================
# Q4: What happens if user has no matching record
# ============================================================================
print("Q4. If a user has no matching record in users.json, the merged values will be __________.")
print("-" * 80)
print("Analysis: Using LEFT JOIN (how='left'), unmatched values become NULL/NaN")
answer_q4 = "NaN"
print(f"✅ ANSWER: {answer_q4}\n")

# ============================================================================
# Q5: Pandas function to combine datasets
# ============================================================================
print("Q5. The Pandas function used to combine datasets based on a key is __________.")
print("-" * 80)
print("Code used: pd.merge(orders, users, on='user_id', how='left')")
answer_q5 = "merge"
print(f"✅ ANSWER: {answer_q5}\n")

# ============================================================================
# Q6: Origin of membership column
# ============================================================================
print("Q6. The column membership in the final dataset originates from the __________ file.")
print("-" * 80)
print("Analysis: membership column exists in users.json")
answer_q6 = "users.json"
print(f"✅ ANSWER: {answer_q6}\n")

# ============================================================================
# Q7: Join key for restaurant details
# ============================================================================
print("Q7. The join key used to combine orders data with restaurant details is __________.")
print("-" * 80)
print("Analysis: Both orders and restaurants have restaurant_id as common key")
answer_q7 = "restaurant_id"
print(f"✅ ANSWER: {answer_q7}\n")

# ============================================================================
# Q8: Column identifying type of food
# ============================================================================
print("Q8. The column that helps identify the type of food served by a restaurant is __________.")
print("-" * 80)
print("Analysis: The 'cuisine' column specifies food type (Indian, Chinese, Italian, Mexican)")
answer_q8 = "cuisine"
print(f"✅ ANSWER: {answer_q8}\n")

# ============================================================================
# Q9: User details repetition in merged dataset
# ============================================================================
print("Q9. If a user places multiple orders, their personal details appear __________ times in the final merged dataset.")
print("-" * 80)
# Example: Check a user with multiple orders
sample_user = final_df.groupby('user_id').size().idxmax()
order_count = final_df[final_df['user_id'] == sample_user].shape[0]
print(f"Example: User {sample_user} placed {order_count} orders")
print(f"Their personal details (name, city, membership) appear {order_count} times")
print("Conclusion: Personal details repeat once per order (equal to number of orders)")
answer_q9 = "multiple"
print(f"✅ ANSWER: {answer_q9}\n")

# Verification
print("\nVerification of column origins:")
print("-" * 80)
print("\nColumns from orders.csv:")
print("  - order_id, user_id, restaurant_id, order_date, total_amount")

print("\nColumns from users.json:")
print("  - user_id, name, city, membership")

print("\nColumns from restaurants.sql:")
print("  - restaurant_id, restaurant_name, cuisine, rating")

# ============================================================================
# FINAL ANSWER SHEET
# ============================================================================
print("\n" + "=" * 80)
print("📋 FINAL FILL-IN-THE-BLANK ANSWER SHEET")
print("=" * 80)
print(f"""
Q1. The column used to join orders.csv and users.json is __________.
    ✅ {answer_q1}

Q2. The dataset containing cuisine and rating information is stored in __________ format.
    ✅ {answer_q2}

Q3. The total number of rows in the final merged dataset is __________.
    ✅ {answer_q3}

Q4. If a user has no matching record in users.json, the merged values will be __________.
    ✅ {answer_q4}

Q5. The Pandas function used to combine datasets based on a key is __________.
    ✅ {answer_q5}

Q6. The column membership in the final dataset originates from the __________ file.
    ✅ {answer_q6}

Q7. The join key used to combine orders data with restaurant details is __________.
    ✅ {answer_q7}

Q8. The column that helps identify the type of food served by a restaurant is __________.
    ✅ {answer_q8}

Q9. If a user places multiple orders, their personal details appear __________ times in the final merged dataset.
    ✅ {answer_q9}
""")
print("=" * 80)
print("✅ ALL FILL-IN-THE-BLANK ANSWERS GENERATED SUCCESSFULLY!")
print("=" * 80)
