# Findings (simulated, seed 42)
- Finding: across 7,197 simulated listings for 900 SKUs in 40 stores, best landed price averaged 19.21% below the median store; 599 SKUs saved over 15% and median price spread was 46.83%.
- Action: rank by landed price (listed + delivery - cashback), not listed price; landed ranking beat listed ranking on 217 SKUs by Rs 18.63 per SKU on average. Flag stale feeds: 194 SKUs had a stale listing as the apparent best price.
- Impact: a trustworthy best-price badge plus stale-price suppression protects the savings promise at checkout; category focus starts with Beauty (19.75% average saving).
- Limits: simulated prices, delivery and cashback; real work needs live feed timestamps, variant matching and checkout-verified prices. Rs shown as INR in outputs.
