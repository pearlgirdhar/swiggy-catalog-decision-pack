# A.3 Data Dictionary - Swiggy Restaurant Catalog

## Dataset Overview

- Source table: data/restaurants_raw.csv
- Data type: Synthetic restaurant catalog data
- Granularity: One row per restaurant listing before duplicate defects
- Raw rows: 1665
- Rows after exact deduplication: 1620
- Final Tier-1 rows: 1257

## Data Dictionary

| Table | Column | Meaning | Unit or Allowed Values | Owning Team | Data-Quality Risk |
|---|---|---|---|---|---|
| restaurants_raw | restaurant_id | Unique listing number | Positive integer | Catalog Management | Exact duplicate records can cause double counting of listings and orders. A1 identified 45 duplicate rows. |
| restaurants_raw | restaurant_name | Name of the restaurant | Text | Restaurant Onboarding | Restaurant names may not be reliable unique identifiers, leading to incorrect grouping of separate listings. |
| restaurants_raw | city | City of the restaurant listing | 12 standardised city names; 8 Tier-1 cities in scope | Regional Operations | Inconsistent case, spaces and alternative city names produced 24 distinct raw spellings, reduced to 12 after standardisation. Additionally, 363 Tier-2 rows were excluded from the analysis. |
| restaurants_raw | cuisine | Main cuisine offered by the restaurant | 12 standardised cuisine categories | Category Management | Inconsistent spelling, case, spaces and hyphens produced 21 distinct raw spellings, reduced to 12 after standardisation. |
| restaurants_raw | price_for_two | Typical price for two people | INR; valid price up to 3000 under the pinned rule | Pricing Operations | 13 impossible prices above INR 3000 were replaced with the valid median of INR 370.0000. |
| restaurants_raw | rating | Average customer rating | Rating scale from 0 to 5 | Customer Experience | 109 blank ratings and 14 impossible ratings above 5 were identified. Impossible ratings were replaced with median 4.1000, followed by filling blanks with mean 4.0911. |
| restaurants_raw | rating_count | Number of customer ratings behind the average rating | Non-negative integer count | Customer Feedback Team | Ratings based on fewer reviews may be less reliable than ratings based on many reviews, affecting cuisine comparisons. |
| restaurants_raw | monthly_orders | Orders received by a restaurant in one month | Non-negative integer count of orders | Order Analytics | 13 negative order values were identified and replaced with the valid median of 278.0000 orders. |
| restaurants_raw | is_chain | Whether the restaurant belongs to a chain | Standard raw values: Yes or No; cleaned values: 1 or 0 | Partner Management | 89 non-standard values were found after deduplication: yes (9), Y (9), no (40) and N (31). These were standardised to binary values. |

## Data Quality and Scope Notes

All defect counts were calculated after exact deduplication
and before standardisation or replacement, except the
duplicate count itself.

Median replacements were calculated using valid values
across all de-duplicated cities before replacement.

The rating mean was calculated after replacing impossible
ratings and before filling blank ratings.

Only the eight specified Tier-1 cities are included in
subsequent business analysis.

## Sources

- outputs/part_a_results.txt
- code/part_a.py
- code/part_a.py
- data/restaurants_raw.csv
