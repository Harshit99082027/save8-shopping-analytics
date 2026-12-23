# Findings (simulated, seed 7)
- Finding: Rs 422,009 of simulated leakage on 15,000 orders, 12.89% of total discount and 1.39% of GMV; 2,687 orders carried leakage, 1,432 stacked above a 25% cap and 1,007 used ineligible coupons.
- Action: pre-checkout rules engine checking eligibility, expiry and a stacking cap before payment, with reason-coded exceptions for ops review. Leakage counted conservatively as the largest component per order to avoid double counting.
- Impact: blocking 85% of leakage recovers Rs 358,707 in scenario on this order base, before any conversion effect, which must be A/B tested.
- Limits: simulated baskets and offer rules; real caps, funding split (store vs platform) and margin by category would replace assumptions.
