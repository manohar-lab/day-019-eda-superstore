# Day 19 - Exploratory Data Analysis (EDA) on Superstore Dataset

## 📊 Project Overview
This project performs Exploratory Data Analysis (EDA) on a real-world retail dataset to uncover business insights related to sales, profit, and customer behavior.

## 🎯 Problem Statement
Analyze retail sales data to:
- Identify top-performing categories
- Understand profit distribution
- Analyze regional performance
- Discover monthly sales trends
- Detect potential loss-making areas

## 📁 Dataset
- Superstore dataset (CSV)
- Contains order, sales, profit, and customer information

## 🛠️ Tools & Technologies
- Python
- Pandas
- Matplotlib

## 🔍 Steps Performed

### 1. Data Loading
- Loaded dataset using Pandas

### 2. Data Cleaning
- Converted "Order Date" to datetime format
- Handled date parsing issues

### 3. Exploratory Data Analysis
- Total Sales calculation
- Sales by Category
- Profit by Category
- Sales by Region
- Monthly Sales Trend

## 📈 Key Insights
- Technology category contributes the highest sales
- Some categories show high sales but lower profit margins
- Certain regions dominate overall sales
- Sales show variation across months indicating seasonal trends
- Negative profit values indicate loss-making transactions

## 📊 Visualizations
- Bar chart for category-wise sales
- Bar chart for profit distribution
- Pie chart for regional sales
- Line chart for monthly sales trends

## ▶️ How to Run
```bash
python analysis.py