# analyzer.py
# COVID-19 database se data load karke Pandas se analyze karta hai

import sqlite3
import pandas as pd

DB_NAME = "covid19.db"

# ─── DB se DataFrames load karo ───────────────────────────────────────
def load_all_data():
    conn = sqlite3.connect(DB_NAME)

    df_countries   = pd.read_sql_query("SELECT * FROM countries",   conn)
    df_historical  = pd.read_sql_query("SELECT * FROM historical",  conn)
    df_continents  = pd.read_sql_query("SELECT * FROM continents",  conn)
    df_global      = pd.read_sql_query("SELECT * FROM global_stats",conn)

    conn.close()

    # date column ko datetime banao
    df_historical["date"] = pd.to_datetime(df_historical["date"])

    # death rate calculate karo
    df_countries["death_rate"] = (
        df_countries["deaths"] / df_countries["cases"] * 100
    ).round(2)

    # recovery rate calculate karo
    df_countries["recovery_rate"] = (
        df_countries["recovered"] / df_countries["cases"] * 100
    ).round(2)

    # daily new cases calculate karo historical mein
    df_historical = df_historical.sort_values("date")
    df_historical["daily_cases"]     = df_historical["cases"].diff().fillna(0)
    df_historical["daily_deaths"]    = df_historical["deaths"].diff().fillna(0)
    df_historical["daily_recovered"] = df_historical["recovered"].diff().fillna(0)

    # negative values 0 kar do (data correction)
    df_historical["daily_cases"]     = df_historical["daily_cases"].clip(lower=0)
    df_historical["daily_deaths"]    = df_historical["daily_deaths"].clip(lower=0)
    df_historical["daily_recovered"] = df_historical["daily_recovered"].clip(lower=0)

    print("✅ Sab data load ho gaya!")
    print(f"   Countries  : {len(df_countries)}")
    print(f"   History    : {len(df_historical)} days")
    print(f"   Continents : {len(df_continents)}")

    return df_countries, df_historical, df_continents, df_global


# ─── Top 10 Countries by Cases ────────────────────────────────────────
def top_countries_by_cases(df, n=10):
    print(f"\n🔥 Top {n} Countries by Total Cases:")
    print("─" * 60)
    top = df.nlargest(n, "cases")[["country", "cases", "deaths", "recovered"]]
    for _, row in top.iterrows():
        print(f"{row['country']:<25} Cases: {row['cases']:>12,}  Deaths: {row['deaths']:>8,}")
    return top


# ─── Top 10 Countries by Death Rate ──────────────────────────────────
def top_countries_by_death_rate(df, n=10):
    print(f"\n💀 Top {n} Countries by Death Rate:")
    print("─" * 60)
    # sirf wo countries jahan cases > 10000 hain
    filtered = df[df["cases"] > 10000]
    top = filtered.nlargest(n, "death_rate")[["country", "death_rate", "cases", "deaths"]]
    for _, row in top.iterrows():
        print(f"{row['country']:<25} Death Rate: {row['death_rate']:>6}%  Cases: {row['cases']:>10,}")
    return top


# ─── Top 10 Countries by Recovery Rate ───────────────────────────────
def top_countries_by_recovery_rate(df, n=10):
    print(f"\n💚 Top {n} Countries by Recovery Rate:")
    print("─" * 60)
    filtered = df[df["cases"] > 10000]
    top = filtered.nlargest(n, "recovery_rate")[["country", "recovery_rate", "cases"]]
    for _, row in top.iterrows():
        print(f"{row['country']:<25} Recovery Rate: {row['recovery_rate']:>6}%")
    return top


# ─── Continent wise Summary ───────────────────────────────────────────
def continent_summary(df):
    print("\n🗺️ Continent-wise Summary:")
    print("─" * 70)
    df_sorted = df.sort_values("cases", ascending=False)
    for _, row in df_sorted.iterrows():
        death_rate = round(row["deaths"] / row["cases"] * 100, 2) if row["cases"] > 0 else 0
        print(f"{row['continent']:<20} Cases: {row['cases']:>12,}  Deaths: {row['deaths']:>8,}  Death Rate: {death_rate}%")
    return df_sorted


# ─── Historical Peak Days ─────────────────────────────────────────────
def historical_peaks(df):
    print("\n📈 Historical Peak Days:")
    print("─" * 50)

    peak_cases_idx     = df["daily_cases"].idxmax()
    peak_deaths_idx    = df["daily_deaths"].idxmax()

    peak_cases_row     = df.loc[peak_cases_idx]
    peak_deaths_row    = df.loc[peak_deaths_idx]

    print(f"Peak Daily Cases  : {int(peak_cases_row['daily_cases']):>10,}  on {peak_cases_row['date'].date()}")
    print(f"Peak Daily Deaths : {int(peak_deaths_row['daily_deaths']):>10,}  on {peak_deaths_row['date'].date()}")


# ─── Global Stats Summary ─────────────────────────────────────────────
def global_summary(df_global, df_countries):
    total_countries = len(df_countries)
    worst_country   = df_countries.nlargest(1, "cases")["country"].values[0]
    best_recovery   = df_countries[df_countries["cases"] > 100000].nlargest(1, "recovery_rate")["country"].values[0]

    print("\n" + "=" * 55)
    print("   🌍 GLOBAL COVID-19 SUMMARY")
    print("=" * 55)
    print(f"   Total Cases      : {df_global['cases'].values[0]:>15,}")
    print(f"   Total Deaths     : {df_global['deaths'].values[0]:>15,}")
    print(f"   Total Recovered  : {df_global['recovered'].values[0]:>15,}")
    print(f"   Active Cases     : {df_global['active'].values[0]:>15,}")
    print(f"   Countries Tracked: {total_countries:>15}")
    print(f"   Most Affected    : {worst_country:>15}")
    print(f"   Best Recovery    : {best_recovery:>15}")
    print("=" * 55)


# ─── Run all analysis ─────────────────────────────────────────────────
if __name__ == "__main__":
    df_countries, df_historical, df_continents, df_global = load_all_data()

    global_summary(df_global, df_countries)
    top_countries_by_cases(df_countries)
    top_countries_by_death_rate(df_countries)
    top_countries_by_recovery_rate(df_countries)
    continent_summary(df_continents)
    historical_peaks(df_historical)

    # CSV save karo notebook ke liye
    df_countries.to_csv("countries_analyzed.csv",   index=False)
    df_historical.to_csv("historical_analyzed.csv", index=False)
    df_continents.to_csv("continents_analyzed.csv", index=False)

    print("\n📁 CSV files save ho gayi!")
    print("   countries_analyzed.csv")
    print("   historical_analyzed.csv")
    print("   continents_analyzed.csv")
    print("\n✅ Analysis complete! Ab visualizer.ipynb kholo 🚀")