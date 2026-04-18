# 🎬 Movie Dataset Analysis (EDA)

## 📌 Project Overview

This project performs an end-to-end **Exploratory Data Analysis (EDA)** on a movie dataset using Python and it's Libraries. It covers the complete workflow from raw data collection and cleaning to statistical analysis, visualization, and recommendation generation.

The objective is to uncover trends, relationships, and insights from movie-related attributes such as:

* Movie Name
* Release Year
* Duration
* Rating
* Likes / Popularity

---

## 🚀 Key Features

* Data collection using web scraping / source extraction
* Raw data cleaning and preprocessing
* Handling missing values and duplicates
* Feature formatting (duration, likes, titles)
* Statistical summaries and distributions
* Correlation analysis
* Visual storytelling with charts
* Movie recommendation lists:

  * Must Watch Movies
  * Under-Rated Movies

---

## 🛠️ Tech Stack

* **Python**
* **Pandas**
* **NumPy**
* **Matplotlib**
* **Seaborn**
* **BeautifulSoup**
* **OpenPyXL**
* **Jupyter Notebook**

---

## 📂 Project Structure

```bash
Movie_Data_Evaluation/
│── data/
│   ├── raw_data/
│   └── clean_data/
│── reports/
│── src/
│── notebooks/
│── README.md
│── .gitignore
│── requirements.txt/

```

---

## 📊 Exploratory Analysis Performed

### 1️⃣ Dataset Understanding

* Total movies analyzed: **238**
* Year range: **1960 to 2025**
* Checked data types, missing values, duplicates

### 2️⃣ Distribution Analysis

* Ratings distribution
* Likes popularity distribution (log scale)
* Movie duration boxplots
* Release year frequency histogram

### 3️⃣ Rankings & Extremes

* Top rated movies
* Worst rated movies
* Most liked movies
* Least liked movies

### 4️⃣ Relationship Analysis

* Duration vs Rating
* Likes vs Rating
* Year vs Duration trends
* Correlation heatmap

---

## 🔍 Key Insights

* Most movies received ratings between **6 and 8**.
* Majority of movies belong to **recent years (post-2008)**.
* Newer decades contain more releases than older decades.
* Duration has **very weak impact** on rating.
* Likes and ratings show a **positive relationship**.
* Average movie duration has slightly decreased over time.

---

## 🎯 Recommendation System Logic

### ⭐ Must Watch Movies

Selected using:

1. Top-rated movies first
2. Then highest likes among top-rated movies

### 💎 Under-Rated Movies

Movies with:

* Strong ratings
  n- Lower-than-average popularity
* Reliable engagement volume

---

## 📈 Outputs Generated

* Cleaned dataset (`movies.xlsx`)
* Must Watch recommendation report
* Under-Rated movie report
* Visual charts and trend analysis

---

## ▶️ How to Run

```bash
# Clone repository - from your project folder
git clone https://github.com/Sumit-Maulekhi/movies-dataset-analysis.git

# Open project folder
cd <proj-folder>

# Install dependencies
pip install -r requirements.txt

# Run notebook
jupyter notebook
```

---

## 🔮 Future Improvements

* Build interactive dashboard using Streamlit / Power BI
* Add genre-wise analysis
  n- Predict ratings using Machine Learning
* Use live movie APIs
* Sentiment analysis on reviews

---

## 🙌 Author

**Sumit Maulekhi**
Aspiring Data Analyst / Data Scientist

---

## ⭐ If you liked this project

Give it a star on GitHub and share feedback!
