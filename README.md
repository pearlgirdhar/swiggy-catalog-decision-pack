# Swiggy Restaurant Catalog Decision Pack

## Project Overview

A business analytics capstone project focused on analysing
restaurant listings, customer demand, cuisine performance
and pricing across Tier-1 Indian cities.

The project uses a synthetic dataset provided in the
capstone assignment, not actual Swiggy operational data.

## Business Objective

Identify opportunities to improve monthly restaurant orders
while maintaining customer satisfaction and catalog quality.

## North Star Metric

Total monthly orders across Tier-1 restaurant listings.

## Tools and Technologies

- Python
- Pandas
- NumPy
- SciPy
- GitHub

## Dataset Fingerprint

```text
restaurants_raw.csv rows = 1665
sum of monthly_orders = 538485
sum of price_for_two = 800700
```

## Part A: Data Foundation

### A1. Cleaning Rules and Rationale

1. **Duplicates:** Exact duplicate rows are removed while
   retaining the first occurrence and original row order
   to prevent double-counting restaurant listings and orders.

2. **Defect counting:** Defects are counted after deduplication
   but before correction to establish an accurate baseline
   of data-quality problems.

3. **Text standardisation:** City names, cuisine names and
   chain indicators are standardised to prevent equivalent
   categories from being treated as separate groups.

4. **Impossible values:** Ratings above 5, prices above
   INR 3000 and negative monthly orders are replaced with
   their respective valid medians because medians are less
   sensitive to extreme values.

5. **Blank ratings:** Missing ratings are filled using the
   mean of non-blank ratings to retain restaurant listings
   and their other useful information.

6. **Geographical scope:** Only the eight specified Tier-1
   cities are retained to align the analysis with the
   defined business decision scope.

7. **Price tiers:** Cleaned prices are classified into
   Budget, Mid, Premium and Luxe tiers to support
   consistent comparisons across pricing segments.

### Order of Statistical Calculations

All three valid medians were calculated on the
deduplicated dataset across all cities, excluding
blank and respective impossible values, before
any impossible values were replaced.

- Median valid rating: 4.1000
- Median valid price: INR 370.0000
- Median valid monthly orders: 278.0000

The mean of non-blank ratings (4.0911, as displayed
in the results file) was calculated after replacing
impossible values but before filling blank ratings.

The calculations use full precision internally.
Rounding is applied when displaying results.

The Tier-1 filter was applied only after these
cleaning operations.

### Price Tier Definitions

| Price tier | Cleaned price for two |
|---|---|
| Budget | Below INR 300 |
| Mid | INR 300 to below INR 600 |
| Premium | INR 600 to below INR 1000 |
| Luxe | INR 1000 and above |

### A2. KPI Tree

See [KPI Tree](docs/kpi_tree.md) for the North Star,
influencing metrics, guardrails and metric ownership.

### A3. Data Dictionary

See [Data Dictionary](docs/data_dictionary.md) for
column definitions, ownership and data-quality risks.

## Part A Results

| Metric | Value |
|---|---:|
| Raw rows | 1665 |
| Duplicate rows | 45 |
| Rows after deduplication | 1620 |
| Tier-1 restaurant listings | 1257 |
| Tier-2 rows excluded | 363 |
| Total monthly orders | 480255 |
| Mean monthly orders | 382.0644 |
| Mean cleaned rating | 4.0872 |

Complete results are available in
[Part A Results](outputs/part_a_results.txt).

## How to Reproduce Part A

Run the following commands from the repository root.

```bash
pip install -r requirements.txt
python generate_data.py
python code/part_a.py
```

The raw dataset and intermediate cleaned CSV are
generated locally and excluded from version control.

## AI Assistance Disclosure

ChatGPT was used to assist with drafting, explaining
and debugging the Part A cleaning code, chain-defect
calculation, repository setup and documentation.

The scripts were executed by the project author,
and the reported results were checked against
the generated outputs.

## Project Progress

- [x] Part A: Frame the Decision and Build the Data Foundation
- [ ] Part B: Diagnostic Analysis
- [ ] Part C: Decision Analysis
- [ ] Part D: AI and Business Communication

This README will be updated as the remaining
parts of the project are completed.
