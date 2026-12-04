# 📚 Amazon Bestselling Books Analysis

An interactive data analytics dashboard that explores Amazon's Top 50 Bestselling Books dataset from 2009 to 2019 using Python, Pandas, Streamlit, and Plotly.

## 🚀 Project Overview

This project analyzes bestselling books to discover patterns in book ratings, prices, genres, authors, and yearly bestseller appearances.

## ✨ Features

- Interactive dashboard with KPI metrics
- Bestseller entries by year
- Fiction vs Non-Fiction comparison
- Top 10 authors by bestseller appearances
- Top 10 most-reviewed books
- Highest-rated books
- Book price distribution
- Interactive filters for year, genre, author, and price
- Search books and download filtered data

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Streamlit
- Plotly

## 📂 Project Structure

```text
Amazon-Bestselling-Books-Analysis/
├── dataset/
│   └── amazon_books.csv
├── visualizations/
├── app.py
├── main.py
├── requirements.txt
└── README.md
```

## 📊 Dataset

Source: [Amazon Top 50 Bestselling Books 2009–2019 — Kaggle](https://www.kaggle.com/datasets/sootersaalu/amazon-top-50-bestselling-books-2009-2019)

The dataset contains 550 bestseller entries with information about book titles, authors, ratings, reviews, prices, years, and genres.

## ⚙️ Installation and Setup

Clone the repository:

```bash
git clone https://github.com/owaish3/amazon-bestselling-books-analysis.git
cd amazon-bestselling-books-analysis
```

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the dashboard:

```bash
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

## 📈 Key Insights

- 550 bestseller entries across 2009–2019.
- 351 unique book titles.
- Average user rating of approximately 4.62.
- Average listed price of approximately $13.10.

## ⚠️ Important Note

Bestseller entries and review counts are not actual sales figures. The analysis describes the available dataset, not total Amazon book sales.

## 👨‍💻 Author

**Owaish Noorus sabah**

GitHub: [@owaish3](https://github.com/owaish3)

---

⭐ If you find this project interesting, consider giving the repository a star!
