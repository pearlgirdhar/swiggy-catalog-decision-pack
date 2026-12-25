# A.2 KPI Tree - Swiggy Restaurant Catalog

## Objective

Increase monthly orders across Tier-1 restaurant listings
while protecting customer experience, catalog diversity
and data quality.

Source: outputs/part_a_results.txt
Dataset: Synthetic restaurant catalog data.

## 1. North Star Metric

| Metric | Formula | Current Value | Owning Team |
|---|---|---|---|
| Total Monthly Orders | SUM(monthly_orders) across Tier-1 listings | 480255 | Category Management |

## 2. Influencing Metrics

| Metric | Formula / Source Key | Current Value | Owning Team | Influence on North Star |
|---|---|---|---|---|
| Listed Restaurants | tier1_rows | 1257 | Restaurant Onboarding | Increasing relevant restaurant listings can expand order opportunities. |
| Average Monthly Orders per Restaurant | mean_monthly_orders | 382.0644 | Growth Team | Increasing orders per restaurant raises total order volume. |
| Budget Restaurant Listings | tier_Budget | 427 | Affordability Category Team | Expanding suitable budget listings may attract price-sensitive customers and increase orders. |

### Mathematical Relationship

Total Monthly Orders =
Listed Restaurants x Average Monthly Orders per Restaurant

1257 x 382.0644 = 480254.9508

Reported North Star = 480255

The small difference of 0.0492 orders is due to rounding
the average monthly orders to four decimal places.

Budget restaurant listings are a component of total
restaurant listings, not an additional multiplier.
Their causal impact on orders has not been established.

## 3. Guardrail Metrics

| Metric | Formula and Calculation | Current Value | Owning Team | Risk of Pushing the North Star |
|---|---|---|---|---|
| Mean Clean Rating | mean_rating_clean | 4.0872 out of 5 | Customer Experience | Rapid restaurant expansion may reduce service quality and average customer ratings. |
| Chain Restaurant Share | (245 / 1257) x 100 | 19.49% | Partner Management | Prioritising high-volume chains may increase chain concentration and reduce independent restaurant representation. |
| Blank Rating Share | (109 / 1620) x 100 | 6.73% | Data Quality Team | Rapid onboarding may increase incomplete rating records and reduce catalog data reliability. |

The blank-rating share is measured across all
de-duplicated restaurants, including Tier-1 and Tier-2
cities, before missing ratings are filled.

## 4. Analytical Classification

This KPI tree is descriptive because it explains the
current order volume and catalog performance.

Part C adds prescriptive analysis by scoring cuisines,
testing the sensitivity of rankings to alternative
weights, and recommending three cuisines for further
catalog investment.
