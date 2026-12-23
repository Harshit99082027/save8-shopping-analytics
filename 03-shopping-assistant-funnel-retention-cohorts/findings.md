# Findings (simulated, seed 123)
- Finding: 58.56% of 20,000 simulated signups compared prices, 57.97% of comparers clicked to a store, 11.15% purchased and 15.37% returned within 30 days. Paid compare rate was 50.70% versus 64.36% organic.
- Action: fix paid landing intent match, prompt price-drop alerts after first comparison (alert users repeated at 22.81% versus 12.49% without, associational), and build referral loops (19.16% repeat, best channel).
- Impact: lifting alert opt-in to 45% implies about 928 extra repeat users per 20,000 signups in scenario if the observed gap held, to be validated by experiment.
- Limits: simulated funnel; alert gap is not causal. Real work needs event-level timestamps, deduplicated users and holdout tests.
