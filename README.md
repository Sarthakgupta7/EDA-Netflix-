# Exploratory Data Analysis on Netflix Dataset

## 📌 Project Overview
This project performs Exploratory Data Analysis (EDA) on a real-world Netflix Movies and TV Shows dataset obtained from Kaggle. The goal is to clean the data, analyze patterns, visualize trends, and derive actionable insights.

## 🛠 Tools & Technologies
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

## 📂 Dataset
- Source: Kaggle (Netflix Movies and TV Shows)
- Records analyzed: 8,794
- Features: 12

## 🔍 Key Steps Performed
- Loaded and explored the dataset
- Handled missing values and removed duplicates
- Performed data cleaning and preprocessing
- Visualized trends such as:
  - Movies vs TV Shows distribution
  - Content growth over years
  - Rating distribution
  - Top content-producing countries
  
## 🗄 SQL Analysis
- Stored cleaned data into a SQLite database.
- Executed SQL queries using GROUP BY, ORDER BY, and LIMIT.
- Analyzed:
  - Movies vs TV Shows distribution
  - Content growth by year
  - Top content-producing countries
  - Rating-wise content distribution


## 📊 Key Insights
- Movies dominate the Netflix catalog compared to TV Shows.
- Content production increased significantly after 2015.
- The United States is the largest contributor of Netflix content.
- Ratings vary significantly between Movies and TV Shows.

## 📁 Project Structure
EDA/
│── dataset/
│ ├── netflix_titles.csv
│ └── eda.py
│── README.md
│── venv/


## ▶️ How to Run the Project
```bash
source venv/bin/activate
python dataset/eda.py
