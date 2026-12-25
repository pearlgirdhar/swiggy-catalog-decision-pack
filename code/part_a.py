
import pandas as pd
import os
import sys

# Import the provided helper functions
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

# Create output folder
os.makedirs("outputs", exist_ok=True)

# ------------------------------------------------
# STEP 1: LOAD RAW DATA
# ------------------------------------------------

df = load_csv("data/restaurants_raw.csv")

raw_rows = len(df)

print("RAW DATA LOADED")
print("Total rows:", raw_rows)

# ------------------------------------------------
# STEP 2: REMOVE EXACT DUPLICATES
# ------------------------------------------------

df = drop_exact_duplicates(df)

rows_after_dedupe = len(df)
duplicate_rows = raw_rows - rows_after_dedupe

# ------------------------------------------------
# STEP 3: COUNT DATA DEFECTS
# ------------------------------------------------

blank_rating = int(df["rating"].isna().sum())

impossible_rating = int((df["rating"] > 5).sum())
impossible_price = int((df["price_for_two"] > 3000).sum())
negative_orders = int((df["monthly_orders"] < 0).sum())

distinct_city_spellings_before = count_distinct(df["city"])
distinct_cuisine_spellings_before = count_distinct(df["cuisine"])

# ------------------------------------------------
# STEP 4: STANDARDISE TEXT
# ------------------------------------------------

def clean_city(value):
    value = str(value).strip().lower()

    synonyms = {
        "bangalore": "Bengaluru",
        "new delhi": "Delhi",
        "bombay": "Mumbai",
        "calcutta": "Kolkata",
        "madras": "Chennai"
    }

    if value in synonyms:
        return synonyms[value]

    return value.title()


def clean_cuisine(value):
    value = str(value).strip().lower()
    value = value.replace("-", " ")

    if value == "fastfood":
        value = "fast food"

    return value.title()


def clean_chain(value):
    value = str(value).strip().lower()

    if value in ["yes", "y"]:
        return 1

    return 0


df["city"] = df["city"].map(clean_city)
df["cuisine"] = df["cuisine"].map(clean_cuisine)
df["is_chain"] = df["is_chain"].map(clean_chain)

distinct_city_after = count_distinct(df["city"])
distinct_cuisine_after = count_distinct(df["cuisine"])

# Check standardisation
assert distinct_city_after == 12
assert distinct_cuisine_after == 12

# ------------------------------------------------
# STEP 5: REPLACE IMPOSSIBLE VALUES WITH MEDIANS
# ------------------------------------------------

median_valid_rating = df.loc[df["rating"] <= 5, "rating"].median()

median_valid_price = df.loc[
    df["price_for_two"] <= 3000, "price_for_two"
].median()

median_valid_orders = df.loc[
    df["monthly_orders"] >= 0, "monthly_orders"
].median()

# Replace impossible values
df.loc[df["rating"] > 5, "rating"] = median_valid_rating

df.loc[
    df["price_for_two"] > 3000, "price_for_two"
] = median_valid_price

df.loc[
    df["monthly_orders"] < 0, "monthly_orders"
] = median_valid_orders

# ------------------------------------------------
# STEP 6: FILL BLANK RATINGS WITH MEAN
# ------------------------------------------------

mean_rating_observed = df["rating"].mean()

df["rating"] = df["rating"].fillna(mean_rating_observed)

# ------------------------------------------------
# STEP 7: FILTER TIER-1 CITIES
# ------------------------------------------------

tier1_cities = [
    "Mumbai", "Delhi", "Bengaluru", "Hyderabad",
    "Chennai", "Kolkata", "Pune", "Ahmedabad"
]

tier1_df = df[df["city"].isin(tier1_cities)].copy()

tier1_rows = len(tier1_df)
tier2_rows_excluded = len(df) - tier1_rows

# ------------------------------------------------
# STEP 8: CREATE PRICE TIERS
# ------------------------------------------------

def assign_price_tier(price):

    if price < 300:
        return "Budget"

    elif price < 600:
        return "Mid"

    elif price < 1000:
        return "Premium"

    else:
        return "Luxe"


tier1_df["price_tier"] = tier1_df["price_for_two"].map(assign_price_tier)

# ------------------------------------------------
# STEP 9: CALCULATE FINAL KPIs
# ------------------------------------------------

chain_restaurants = int(tier1_df["is_chain"].sum())

tier_Budget = int((tier1_df["price_tier"] == "Budget").sum())
tier_Mid = int((tier1_df["price_tier"] == "Mid").sum())
tier_Premium = int((tier1_df["price_tier"] == "Premium").sum())
tier_Luxe = int((tier1_df["price_tier"] == "Luxe").sum())

total_monthly_orders = tier1_df["monthly_orders"].sum()
mean_monthly_orders = tier1_df["monthly_orders"].mean()
mean_rating_clean = tier1_df["rating"].mean()

# ------------------------------------------------
# STEP 10: SAVE CLEANED DATA
# ------------------------------------------------

tier1_df.to_csv(
    "outputs/restaurants_clean.csv",
    index=False,
    float_format="%.4f"
)

# ------------------------------------------------
# STEP 11: SAVE RESULTS
# ------------------------------------------------

results = {
    "raw_rows": raw_rows,
    "duplicate_rows": duplicate_rows,
    "rows_after_dedupe": rows_after_dedupe,
    "blank_rating": blank_rating,
    "impossible_rating": impossible_rating,
    "impossible_price": impossible_price,
    "negative_orders": negative_orders,
    "distinct_city_spellings_before": distinct_city_spellings_before,
    "distinct_cuisine_spellings_before": distinct_cuisine_spellings_before,
    "distinct_city_after": distinct_city_after,
    "distinct_cuisine_after": distinct_cuisine_after,
    "median_valid_rating": median_valid_rating,
    "median_valid_price": median_valid_price,
    "median_valid_orders": median_valid_orders,
    "mean_rating_observed": mean_rating_observed,
    "tier1_rows": tier1_rows,
    "tier2_rows_excluded": tier2_rows_excluded,
    "chain_restaurants": chain_restaurants,
    "tier_Budget": tier_Budget,
    "tier_Mid": tier_Mid,
    "tier_Premium": tier_Premium,
    "tier_Luxe": tier_Luxe,
    "total_monthly_orders": total_monthly_orders,
    "mean_monthly_orders": mean_monthly_orders,
    "mean_rating_clean": mean_rating_clean
}

with open("outputs/part_a_results.txt", "w") as f:

    for key, value in results.items():
        f.write(f"{key} = {fmt(value)}\n")


print("\nPART A DATA CLEANING COMPLETED!")
print("Raw rows:", raw_rows)
print("Duplicates removed:", duplicate_rows)
print("Tier-1 rows:", tier1_rows)
print("Tier-2 rows excluded:", tier2_rows_excluded)
print("Total monthly orders:", total_monthly_orders)
print("\nFiles saved successfully!")
print("1. outputs/restaurants_clean.csv")
print("2. outputs/part_a_results.txt")


# A3: Chain status data-quality check
raw_a3 = load_csv("data/restaurants_raw.csv")
dedup_a3 = drop_exact_duplicates(raw_a3)

chain_defects = int(
    (~dedup_a3["is_chain"].isin(["Yes", "No"])).sum()
)

print("Rows after deduplication:", len(dedup_a3))
print("Chain status defects:", chain_defects)
