import sys
sys.path.insert(0, ".")

from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

TIER1 = ["Mumbai", "Delhi", "Bengaluru", "Hyderabad", "Chennai", "Kolkata", "Pune", "Ahmedabad"]

CITY_SYNONYMS = {
    "bangalore": "Bengaluru",
    "new delhi": "Delhi",
    "bombay": "Mumbai",
    "calcutta": "Kolkata",
    "madras": "Chennai",
}


def clean_city(x):
    s = str(x).strip().lower()
    if s in CITY_SYNONYMS:
        return CITY_SYNONYMS[s]
    return s.title()


def clean_cuisine(x):
    s = str(x).strip().lower().replace("-", " ")
    if s == "fastfood":
        s = "fast food"
    return s.title()


def clean_chain(x):
    s = str(x).strip().lower()
    if s == "yes" or s == "y":
        return 1
    return 0


def price_tier(p):
    if p < 300:
        return "Budget"
    if p < 600:
        return "Mid"
    if p < 1000:
        return "Premium"
    return "Luxe"


def run_part_a():
    """Apply the pinned cleaning rules in order. Returns (clean_tier1_table, results_dict, extras_dict)."""
    raw = load_csv("data/restaurants_raw.csv")
    res = {}
    extras = {}

    # Rule 1: duplicates (count before dropping)
    res["raw_rows"] = len(raw)
    df = drop_exact_duplicates(raw).copy()
    res["duplicate_rows"] = res["raw_rows"] - len(df)
    res["rows_after_dedupe"] = len(df)

    # Rule 2: count the defects (after dedupe, before any replacement)
    res["blank_rating"] = int(df["rating"].isna().sum())
    res["impossible_rating"] = int((df["rating"] > 5).sum())
    res["impossible_price"] = int((df["price_for_two"] > 3000).sum())
    res["negative_orders"] = int((df["monthly_orders"] < 0).sum())
    res["distinct_city_spellings_before"] = count_distinct(df["city"])
    res["distinct_cuisine_spellings_before"] = count_distinct(df["cuisine"])
    # extra count needed for the data dictionary (is_chain not exactly Yes or No)
    extras["is_chain_not_exact_yes_no"] = int((~df["is_chain"].isin(["Yes", "No"])).sum())

    # Rule 3: standardise text
    df["city"] = df["city"].map(clean_city)
    df["cuisine"] = df["cuisine"].map(clean_cuisine)
    df["is_chain"] = df["is_chain"].map(clean_chain)
    res["distinct_city_after"] = count_distinct(df["city"])
    res["distinct_cuisine_after"] = count_distinct(df["cuisine"])

    # Rule 4: impossible values -> median of valid values (all medians computed BEFORE replacing)
    med_rating = df[df["rating"] <= 5]["rating"].median()
    med_price = df[df["price_for_two"] <= 3000]["price_for_two"].median()
    med_orders = df[df["monthly_orders"] >= 0]["monthly_orders"].median()
    res["median_valid_rating"] = float(med_rating)
    res["median_valid_price"] = float(med_price)
    res["median_valid_orders"] = float(med_orders)
    df.loc[df["rating"] > 5, "rating"] = med_rating
    df.loc[df["price_for_two"] > 3000, "price_for_two"] = med_price
    df.loc[df["monthly_orders"] < 0, "monthly_orders"] = med_orders

    # Rule 5: blank ratings -> mean of non-blank ratings (after rule 4, before filling)
    mean_obs = df["rating"].mean()
    res["mean_rating_observed"] = float(mean_obs)
    df["rating"] = df["rating"].fillna(mean_obs)

    # Rule 6: scope to the eight Tier-1 cities
    tier1 = df[df["city"].isin(TIER1)].copy()
    res["tier1_rows"] = len(tier1)
    res["tier2_rows_excluded"] = len(df) - len(tier1)
    res["chain_restaurants"] = int(tier1["is_chain"].sum())

    # Rule 7: price tier
    tier1["price_tier"] = tier1["price_for_two"].map(price_tier)
    for name in ["Budget", "Mid", "Premium", "Luxe"]:
        res["tier_" + name] = int((tier1["price_tier"] == name).sum())

    res["total_monthly_orders"] = int(tier1["monthly_orders"].sum())
    res["mean_monthly_orders"] = float(tier1["monthly_orders"].mean())
    res["mean_rating_clean"] = float(tier1["rating"].mean())

    return tier1, res, extras


if __name__ == "__main__":
    import os
    os.makedirs("outputs", exist_ok=True)

    # fingerprint (from the raw file)
    raw = load_csv("data/restaurants_raw.csv")
    fp = [
        "restaurants_raw.csv rows = " + str(len(raw)),
        "sum of monthly_orders = " + str(int(raw["monthly_orders"].sum())),
        "sum of price_for_two = " + str(int(raw["price_for_two"].sum())),
    ]
    with open("outputs/fingerprint.txt", "w") as f:
        f.write("\n".join(fp) + "\n")
    print("\n".join(fp))

    tier1, res, extras = run_part_a()
    with open("outputs/part_a_results.txt", "w") as f:
        for k, v in res.items():
            f.write(k + " = " + fmt(v) + "\n")
    print()
    for k, v in res.items():
        print(k, "=", fmt(v))
    print()
    print("extra (for data dictionary): is_chain not exactly Yes/No =", extras["is_chain_not_exact_yes_no"])
