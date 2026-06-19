# scraper.py
# disease.sh API se COVID-19 data fetch karta hai — no API key needed!

import requests
import datetime

# ─── API Base URL ─────────────────────────────────────────────────────
BASE_URL = "https://disease.sh/v3/covid-19"

# ─── Global Stats Fetch ───────────────────────────────────────────────
def fetch_global_stats():
    print("🌍 Global stats fetch ho rahi hain...")

    url = f"{BASE_URL}/all"
    response = requests.get(url)
    data = response.json()

    global_stats = {
        "cases"          : data["cases"],
        "deaths"         : data["deaths"],
        "recovered"      : data["recovered"],
        "active"         : data["active"],
        "critical"       : data["critical"],
        "tests"          : data["tests"],
        "population"     : data["population"],
        "fetched_at"     : str(datetime.datetime.now())
    }

    print(f"✅ Global Cases: {global_stats['cases']:,}")
    print(f"✅ Global Deaths: {global_stats['deaths']:,}")
    print(f"✅ Global Recovered: {global_stats['recovered']:,}")
    return global_stats


# ─── All Countries Data Fetch ─────────────────────────────────────────
def fetch_all_countries():
    print("\n🌐 Sab countries ka data fetch ho raha hai...")

    url = f"{BASE_URL}/countries?sort=cases"
    response = requests.get(url)
    data = response.json()

    countries = []
    for country in data:
        countries.append({
            "country"          : country.get("country", "Unknown"),
            "continent"        : country.get("continent", "Unknown"),
            "population"       : country.get("population", 0),
            "cases"            : country.get("cases", 0),
            "deaths"           : country.get("deaths", 0),
            "recovered"        : country.get("recovered", 0),
            "active"           : country.get("active", 0),
            "critical"         : country.get("critical", 0),
            "tests"            : country.get("tests", 0),
            "cases_per_million": country.get("casesPerOneMillion", 0),
            "deaths_per_million": country.get("deathsPerOneMillion", 0),
            "fetched_at"       : str(datetime.datetime.now())
        })

    print(f"✅ {len(countries)} countries ka data fetch ho gaya!")
    return countries


# ─── Historical Data Fetch (Global Timeline) ─────────────────────────
def fetch_historical():
    print("\n📈 Historical timeline data fetch ho raha hai...")

    url = f"{BASE_URL}/historical/all?lastdays=365"
    response = requests.get(url)
    data = response.json()

    historical = []

    cases_data     = data.get("cases", {})
    deaths_data    = data.get("deaths", {})
    recovered_data = data.get("recovered", {})

    for date in cases_data:
        historical.append({
            "date"      : date,
            "cases"     : cases_data.get(date, 0),
            "deaths"    : deaths_data.get(date, 0),
            "recovered" : recovered_data.get(date, 0)
        })

    print(f"✅ {len(historical)} days ka historical data fetch ho gaya!")
    return historical


# ─── Continent Data Fetch ─────────────────────────────────────────────
def fetch_continents():
    print("\n🗺️ Continent-wise data fetch ho raha hai...")

    url = f"{BASE_URL}/continents"
    response = requests.get(url)
    data = response.json()

    continents = []
    for c in data:
        continents.append({
            "continent"  : c.get("continent", "Unknown"),
            "cases"      : c.get("cases", 0),
            "deaths"     : c.get("deaths", 0),
            "recovered"  : c.get("recovered", 0),
            "active"     : c.get("active", 0),
            "population" : c.get("population", 0),
            "tests"      : c.get("tests", 0)
        })

    print(f"✅ {len(continents)} continents ka data fetch ho gaya!")
    return continents


# ─── Test karo ────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 50)
    print("   🦠 COVID-19 Data Scraper — disease.sh")
    print("=" * 50)

    global_stats = fetch_global_stats()
    countries    = fetch_all_countries()
    historical   = fetch_historical()
    continents   = fetch_continents()

    print("\n" + "=" * 50)
    print("✅ Sab data fetch ho gaya!")
    print(f"   Countries : {len(countries)}")
    print(f"   History   : {len(historical)} days")
    print(f"   Continents: {len(continents)}")
    print("=" * 50)