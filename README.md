# 🍕 Food Delivery Hackathon - Complete Solution

## 📋 Overview
This project combines three different data sources (CSV, JSON, and SQL) to create a unified food delivery dataset and perform comprehensive analysis.

## 📂 Input Files
- **orders.csv** - Transactional data (10,000 orders)
- **users.json** - User master data (3,000 users)
- **restaurants.sql** - Restaurant master data (500 restaurants)

## 🎯 Output
- **final_food_delivery_dataset.csv** - The complete merged dataset (source of truth for all analysis)

---

## 🚀 Quick Start

### Prerequisites
```bash
pip install pandas
```

### Step 1: Data Loading & Merging
```bash
python step1_load_and_merge.py
```
This script:
- Loads orders.csv (transactional data)
- Loads users.json (user data)
- Loads restaurants.sql into SQLite database
- Performs LEFT JOIN on user_id and restaurant_id
- Creates final_food_delivery_dataset.csv

### Step 2: Complete Analysis
```bash
python step2_hackathon_analysis.py
```
Answers all 10 hackathon questions with detailed output.

### Step 3: Quick Reference
```bash
python step3_quick_reference.py
```
Individual code snippets for each question.

---

## 📊 Hackathon Questions & Answers

### 1️⃣ City with Highest Gold Member Revenue
**Answer:** Chennai (₹1,080,909.79)

```python
final_df[final_df['membership']=="Gold"] \
    .groupby("city")['total_amount'] \
    .sum().idxmax()
```

### 2️⃣ Cuisine with Highest Average Order Value
**Answer:** Mexican (₹808.02)

```python
final_df.groupby("cuisine")['total_amount'].mean().idxmax()
```

### 3️⃣ Users with Total Orders > ₹1000
**Answer:** 2,544 users (88.24%)

```python
count = (
    final_df.groupby("user_id")['total_amount']
    .sum()
    .gt(1000)
    .sum()
)
```

### 4️⃣ Rating Range Generating Highest Revenue
**Answer:** 4.6–5.0 (₹2,197,030.75)

```python
bins = [3.0, 3.5, 4.0, 4.5, 5.0]
labels = ["3.0–3.5", "3.6–4.0", "4.1–4.5", "4.6–5.0"]

final_df['rating_range'] = pd.cut(final_df['rating'], bins=bins, labels=labels)
final_df.groupby("rating_range", observed=True)['total_amount'].sum().idxmax()
```

### 5️⃣ Gold Members - Highest AOV City
**Answer:** Chennai (₹808.46)

```python
final_df[final_df['membership']=="Gold"] \
    .groupby("city")['total_amount'] \
    .mean().idxmax()
```

### 6️⃣ Cuisine with Lowest Restaurants but Strong Revenue
**Answer:** Chinese (120 restaurants, ₹1,930,504.65)

```python
restaurant_counts = final_df.groupby("cuisine")['restaurant_id'].nunique()
revenue = final_df.groupby("cuisine")['total_amount'].sum()
restaurant_counts.sort_values().head()
```

### 7️⃣ Percentage of Orders by Gold Members
**Answer:** 50%

```python
gold_pct = (
    final_df[final_df['membership']=="Gold"].shape[0]
    / final_df.shape[0]
) * 100
round(gold_pct)
```

### 8️⃣ Highest AOV Restaurant with <20 Orders
**Answer:** Restaurant_294 (₹1,040.22 AOV, 13 orders)

```python
stats = final_df.groupby("restaurant_name").agg(
    avg_order=('total_amount','mean'),
    total_orders=('order_id','count')
)

stats[stats['total_orders'] < 20].sort_values(
    by='avg_order', ascending=False
).head(1)
```

### 9️⃣ Highest Revenue Combination (Membership + Cuisine)
**Answer:** Regular + Mexican (₹1,072,943.30)

```python
final_df.groupby(['membership','cuisine'])['total_amount'] \
    .sum().idxmax()
```

### 🔟 Highest Revenue Quarter
**Answer:** 2023Q3 (₹2,037,385.10)

```python
final_df['order_date'] = pd.to_datetime(final_df['order_date'])
final_df['quarter'] = final_df['order_date'].dt.to_period("Q")

final_df.groupby("quarter")['total_amount'].sum().idxmax()
```

---

## 📈 Dataset Statistics

- **Total Orders:** 10,000
- **Total Users:** 2,883
- **Total Restaurants:** 500
- **Total Cities:** 4 (Chennai, Pune, Bangalore, Hyderabad)
- **Total Cuisines:** 4 (Chinese, Indian, Italian, Mexican)
- **Date Range:** 2023-01-01 to 2024-01-01
- **Total Revenue:** ₹8,011,624.12
- **Average Order Value:** ₹801.16
- **Gold Members:** 49.9% of orders
- **Regular Members:** 50.1% of orders

---

## 🗂️ Project Structure

```
d:\MCA\interview prip\intern\
│
├── orders.csv                           # Sample transactional data
├── users.json                           # Sample user data
├── restaurants.sql                      # Sample restaurant data
├── restaurants.db                       # Generated SQLite database
│
├── step1_load_and_merge.py             # Data integration script
├── step2_hackathon_analysis.py         # Complete analysis
├── step3_quick_reference.py            # Individual code snippets
│
├── final_food_delivery_dataset.csv     # ⭐ Final merged dataset
└── README.md                            # This file
```

---

## 🔍 Data Integration Process

### Step 1: Load CSV Data
```python
orders = pd.read_csv("orders.csv")
```
**Expected Columns:** order_id, user_id, restaurant_id, order_date, total_amount, quantity

### Step 2: Load JSON Data
```python
users = pd.read_json("users.json")
```
**Expected Columns:** user_id, user_name, city, membership, signup_date

### Step 3: Load SQL Data
```python
conn = sqlite3.connect("restaurants.db")
cursor = conn.cursor()

with open("restaurants.sql", "r") as f:
    sql_script = f.read()

cursor.executescript(sql_script)
restaurants = pd.read_sql("SELECT * FROM restaurants", conn)
```
**Expected Columns:** restaurant_id, restaurant_name, city, cuisine, rating

### Step 4: Merge Data (LEFT JOIN)
```python
# Join 1: Orders + Users
orders_users = pd.merge(orders, users, on="user_id", how="left")

# Join 2: Add Restaurants
final_df = pd.merge(orders_users, restaurants, on="restaurant_id", how="left")
```

### Step 5: Create Final Dataset
```python
final_df.to_csv("final_food_delivery_dataset.csv", index=False)
```

---

## 💡 Key Insights

1. **Chennai dominates Gold member revenue** - Both in total revenue and average order value
2. **Mexican cuisine has the highest AOV** - Despite not having the most restaurants
3. **High-value customers are common** - 88% of users have spent over ₹1000
4. **Quality matters** - Restaurants with 4.6-5.0 ratings generate the most revenue
5. **Regular customers prefer Mexican** - The highest revenue comes from Regular members ordering Mexican food
6. **Q3 is peak season** - Third quarter of 2023 generated the highest revenue
7. **Gold membership is popular** - Almost 50-50 split between Gold and Regular members

---

## 🛠️ Technical Notes

### Column Naming Issue
After merging, there are two `restaurant_name` columns:
- `restaurant_name_x` - From orders.csv
- `restaurant_name_y` - From restaurants.sql (authoritative)

**Solution:** Use `restaurant_name_y` as the correct restaurant name.

```python
final_df['restaurant_name'] = final_df['restaurant_name_y']
```

### Date Handling
Convert order_date to datetime for time-based analysis:
```python
final_df['order_date'] = pd.to_datetime(final_df['order_date'])
```

### Missing Values
All joins use LEFT JOIN to retain all orders. Check for missing values:
```python
final_df.isnull().sum()
```

---

## 📝 Notes for Students

1. **Always use final_food_delivery_dataset.csv** as your source of truth
2. **Understand the joins** - LEFT JOIN ensures no orders are lost
3. **Clean your data** - Handle duplicates and missing values
4. **Validate results** - Cross-check calculations with raw data
5. **Document assumptions** - Note any data quality issues

---

## ✅ Checklist

- [x] Load orders.csv
- [x] Load users.json
- [x] Load restaurants.sql
- [x] Merge datasets using LEFT JOIN
- [x] Create final_food_delivery_dataset.csv
- [x] Answer all 10 hackathon questions
- [x] Generate comprehensive analysis report
- [x] Create quick reference guide

---

## 🎓 Learning Outcomes

Students will learn:
- Multi-format data integration (CSV, JSON, SQL)
- Pandas merging and joining techniques
- SQLite database operations
- Group-by aggregations
- Time series analysis
- Business metrics calculation (AOV, revenue, percentages)
- Data cleaning and validation

---

## 📞 Support

For questions or issues:
1. Check the README
2. Review the code comments in the Python scripts
3. Examine the output from step2_hackathon_analysis.py
4. Use step3_quick_reference.py for individual snippets

---

**🎉 Ready for the Hackathon! All datasets merged and analyzed successfully.**
