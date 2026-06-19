# 🦠 COVID-19 Global Stats Analyzer

A end-to-end Python data analytics project that fetches real-time
COVID-19 data from a public API, stores it in a SQLite database,
analyzes it with Pandas, and visualizes insights through
a Jupyter Notebook.

---

## 🔥 What This Project Does

- Fetches **live COVID-19 data** for 230+ countries — no API key needed
- Stores data in a structured **SQLite database** (4 tables)
- Analyzes **death rates, recovery rates, peak days, and trends**
- Visualizes insights through **6 professional charts**

---

## 📁 Project Structure

```
covid-stats-analyzer/
│
├── scraper.py              # disease.sh API se data fetch
├── database.py             # SQLite mein 4 tables store
├── analyzer.py             # Pandas se analysis + CSV export
├── visualizer.ipynb        # Jupyter Notebook — 6 charts
├── requirements.txt        # Required libraries
└── README.md               # Project documentation
```

---

## 📊 Visualizations

| Chart | Insight |
|-------|---------|
| 🌍 Top 10 Countries by Cases | Most affected countries globally |
| 📈 Daily Cases & Deaths Timeline | How pandemic spread over 365 days |
| 💉 Death Rate vs Recovery Rate | Country-wise health outcome comparison |
| 🗺️ Continent-wise Breakdown | Pie + bar chart by continent |
| 🔴 Cases vs Deaths Scatter | Bubble chart — size & color = severity |
| ☁️ Word Cloud | Countries sized by total case count |

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| `requests` | REST API calls to disease.sh |
| `SQLite3` | Local 4-table database |
| `Pandas` | Data processing & analysis |
| `Matplotlib` | Charts & graphs |
| `Seaborn` | Styled visualizations |
| `WordCloud` | Country word cloud |
| `Jupyter Notebook` | Interactive analysis environment |

---

## 📡 Data Source

**disease.sh** — Open Disease Data API
- 🔗 https://disease.sh
- ✅ Free to use
- ✅ No API key required
- ✅ Real-time + historical data
- ✅ 230+ countries covered

### API Endpoints Used:

| Endpoint | Data |
|----------|------|
| `/v3/covid-19/all` | Global stats |
| `/v3/covid-19/countries` | All countries data |
| `/v3/covid-19/historical/all?lastdays=365` | 365-day timeline |
| `/v3/covid-19/continents` | Continent breakdown |

---

## ⚙️ Setup & Installation

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/covid-stats-analyzer.git
cd covid-stats-analyzer
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

---

## 🚀 How to Run

### Step 1 — Fetch & Store Data
```bash
python database.py
```

### Step 2 — Analyze Data
```bash
python analyzer.py
```

### Step 3 — Open Jupyter Notebook
```bash
jupyter notebook visualizer.ipynb
```
Run all cells to generate charts!

---

## 📈 Sample Insights

```
=======================================================
   🦠 COVID-19 GLOBAL ANALYZER — FINAL SUMMARY
=======================================================
   Total Countries Tracked : 230
   Most Affected Country   : USA
   Highest Death Rate      : Yemen
   Best Recovery Rate      : India
   Peak Daily Cases On     : 2022-01-14
=======================================================
```

---

## 💡 Future Improvements

- [ ] Add vaccination data analysis
- [ ] Schedule automatic daily data refresh
- [ ] Add country-wise search functionality
- [ ] Build interactive Streamlit dashboard
- [ ] Add 7-day rolling average trendline
- [ ] Export full report as PDF

---

## 🎓 Skills Demonstrated

This project demonstrates skills from the
**Python for Everybody Specialization** — University of Michigan:

✅ Python Programming
✅ Data Structures (Lists, Dictionaries)
✅ Web Data Access (REST API with requests)
✅ Database Management (SQLite — 4 tables)
✅ Data Processing & Visualization (Pandas, Matplotlib, Seaborn)

---

## 👤 Author

**Muhammad Shahbaz Khan**
📧 [muhammadshahbazkhan021@gmail.com]
🔗 [https://www.linkedin.com/in/muhammad-shahbaz-khan-analyst/]

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
