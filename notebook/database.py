# database.py
# COVID-19 data ko SQLite database mein store karta hai

import sqlite3
import datetime

DB_NAME = "covid19.db"

# ─── Tables banao ─────────────────────────────────────────────────────
def create_tables():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Global Stats Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS global_stats (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            cases       INTEGER,
            deaths      INTEGER,
            recovered   INTEGER,
            active      INTEGER,
            critical    INTEGER,
            tests       INTEGER,
            population  INTEGER,
            fetched_at  TEXT
        )
    """)

    # Countries Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS countries (
            country             TEXT PRIMARY KEY,
            continent           TEXT,
            population          INTEGER,
            cases               INTEGER,
            deaths              INTEGER,
            recovered           INTEGER,
            active              INTEGER,
            critical            INTEGER,
            tests               INTEGER,
            cases_per_million   REAL,
            deaths_per_million  REAL,
            fetched_at          TEXT
        )
    """)

    # Historical Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS historical (
            date        TEXT PRIMARY KEY,
            cases       INTEGER,
            deaths      INTEGER,
            recovered   INTEGER
        )
    """)

    # Continents Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS continents (
            continent   TEXT PRIMARY KEY,
            cases       INTEGER,
            deaths      INTEGER,
            recovered   INTEGER,
            active      INTEGER,
            population  INTEGER,
            tests       INTEGER
        )
    """)

    conn.commit()
    conn.close()
    print("✅ Database aur tables ready hain!")


# ─── Global Stats Insert ──────────────────────────────────────────────
def insert_global_stats(data):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO global_stats (
            cases, deaths, recovered, active,
            critical, tests, population, fetched_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data["cases"],
        data["deaths"],
        data["recovered"],
        data["active"],
        data["critical"],
        data["tests"],
        data["population"],
        data["fetched_at"]
    ))

    conn.commit()
    conn.close()
    print("✅ Global stats save ho gayi!")


# ─── Countries Insert ─────────────────────────────────────────────────
def insert_countries(countries):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    new_count  = 0
    skip_count = 0

    for c in countries:
        try:
            cursor.execute("""
                INSERT OR REPLACE INTO countries (
                    country, continent, population, cases, deaths,
                    recovered, active, critical, tests,
                    cases_per_million, deaths_per_million, fetched_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                c["country"],
                c["continent"],
                c["population"],
                c["cases"],
                c["deaths"],
                c["recovered"],
                c["active"],
                c["critical"],
                c["tests"],
                c["cases_per_million"],
                c["deaths_per_million"],
                c["fetched_at"]
            ))
            new_count += 1
        except sqlite3.IntegrityError:
            skip_count += 1

    conn.commit()
    conn.close()
    print(f"✅ {new_count} countries save huin!")
    if skip_count:
        print(f"⚠️ {skip_count} duplicates skip hue.")


# ─── Historical Insert ────────────────────────────────────────────────
def insert_historical(historical):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    new_count  = 0
    skip_count = 0

    for row in historical:
        try:
            cursor.execute("""
                INSERT OR IGNORE INTO historical (
                    date, cases, deaths, recovered
                )
                VALUES (?, ?, ?, ?)
            """, (
                row["date"],
                row["cases"],
                row["deaths"],
                row["recovered"]
            ))
            new_count += 1
        except sqlite3.IntegrityError:
            skip_count += 1

    conn.commit()
    conn.close()
    print(f"✅ {new_count} historical records save hue!")
    if skip_count:
        print(f"⚠️ {skip_count} duplicates skip hue.")


# ─── Continents Insert ────────────────────────────────────────────────
def insert_continents(continents):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    for c in continents:
        cursor.execute("""
            INSERT OR REPLACE INTO continents (
                continent, cases, deaths, recovered,
                active, population, tests
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            c["continent"],
            c["cases"],
            c["deaths"],
            c["recovered"],
            c["active"],
            c["population"],
            c["tests"]
        ))

    conn.commit()
    conn.close()
    print(f"✅ {len(continents)} continents save hue!")


# ─── Summary print karo ───────────────────────────────────────────────
def print_summary():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM countries")
    countries_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM historical")
    historical_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM continents")
    continents_count = cursor.fetchone()[0]

    conn.close()

    print("\n" + "=" * 45)
    print("   📦 DATABASE SUMMARY")
    print("=" * 45)
    print(f"   Countries  : {countries_count}")
    print(f"   History    : {historical_count} days")
    print(f"   Continents : {continents_count}")
    print("=" * 45)


# ─── Test karo ────────────────────────────────────────────────────────
if __name__ == "__main__":
    from scraper import (
        fetch_global_stats,
        fetch_all_countries,
        fetch_historical,
        fetch_continents
    )

    print("=" * 45)
    print("   🦠 COVID-19 Database Setup")
    print("=" * 45)

    # Step 1: Tables banao
    create_tables()

    # Step 2: Data fetch karo
    global_stats = fetch_global_stats()
    countries    = fetch_all_countries()
    historical   = fetch_historical()
    continents   = fetch_continents()

    # Step 3: DB mein save karo
    print("\n💾 Database mein save ho raha hai...")
    insert_global_stats(global_stats)
    insert_countries(countries)
    insert_historical(historical)
    insert_continents(continents)

    # Step 4: Summary
    print_summary()