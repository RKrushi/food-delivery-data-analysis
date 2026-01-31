# 🍕 Food Delivery Hackathon Analysis

A comprehensive data analysis project combining multiple data sources (CSV, JSON, SQL) to analyze food delivery patterns and answer hackathon questions.

## 📁 Project Structure

```
├── Food_Delivery_Hackathon_Analysis.ipynb  # Main Jupyter Notebook with complete analysis
├── step1_load_and_merge.py                 # Data loading and merging script
├── step2_hackathon_analysis.py             # Complete analysis with all questions
├── step3_quick_reference.py                # Quick reference code snippets
├── hackathon_final_answers.py              # Multiple choice answers
├── hackathon_numerical_answers.py          # Numerical answers
├── hackathon_fillblank_answers.py          # Fill-in-the-blank answers
├── final_food_delivery_dataset.csv         # Final merged dataset
├── orders.csv                              # Sample transactional data
├── users.json                              # Sample user data
└── restaurants.sql                         # Sample restaurant data
```

## 🚀 Quick Start

### Prerequisites
```bash
pip install pandas jupyter notebook
```

### Option 1: Run Jupyter Notebook
```bash
jupyter notebook
```
Then open `Food_Delivery_Hackathon_Analysis.ipynb`

### Option 2: Run Python Scripts
```bash
# Load and merge data
python step1_load_and_merge.py

# Run complete analysis
python step2_hackathon_analysis.py

# Get quick answers
python hackathon_final_answers.py
```

## 📊 Features

### Data Integration
- Load CSV (orders.csv)
- Load JSON (users.json)
- Load SQL (restaurants.sql)
- Merge using LEFT JOIN on `user_id` and `restaurant_id`

### Analysis Includes
- ✅ 10 Multiple Choice Questions
- ✅ 6 Numerical Questions
- ✅ 9 Fill-in-the-Blank Questions
- ✅ Complete Dataset Statistics
- ✅ Insights and Visualizations

## 📈 Key Findings

- **Top Revenue City (Gold):** Chennai (₹1,080,909.79)
- **Highest AOV Cuisine:** Mexican (₹808.02)
- **Total Orders:** 10,000
- **Total Users:** 2,883
- **Total Revenue:** ₹8,011,624.12

## 🔑 Answers Summary

### Multiple Choice
1. Chennai - Highest Gold member revenue
2. Mexican - Highest average order value
3. \> 2000 - Users with orders > ₹1000
4. 4.6–5.0 - Highest revenue rating range
5. Chennai - Gold members highest AOV city
6. Chinese - Lowest restaurants, strong revenue
7. 50% - Gold member order percentage
8. Restaurant_294 - Highest AOV with <20 orders
9. Gold + Italian cuisine - Highest revenue combo
10. Q3 (Jul–Sep) - Highest revenue quarter

### Numerical Answers
1. 4987 - Gold member orders
2. 1889367 - Hyderabad revenue
3. 2883 - Distinct users
4. 797.15 - Gold AOV
5. 3374 - Orders with rating ≥ 4.5
6. 1337 - Gold orders in top city

## 📖 Documentation

See [README.md](README.md) for detailed documentation and code explanations.

## 👨‍💻 Author

MCA Student - Food Delivery Data Analysis Project

## 📅 Date

January 31, 2026
