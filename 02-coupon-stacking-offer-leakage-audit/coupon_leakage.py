"""Fixed-seed simulated coupon/offer leakage audit. NOT Save8 data."""
import numpy as np, pandas as pd, json, os
rng=np.random.default_rng(7); os.makedirs("outputs",exist_ok=True)
n=15000
basket=rng.lognormal(np.log(1600),0.7,n)
coupon_pct=rng.choice([0,0.05,0.10,0.15,0.20],n,p=[.35,.25,.22,.12,.06])
cashback_pct=rng.choice([0,0.02,0.05,0.10],n,p=[.55,.25,.15,.05])
bank_offer=rng.choice([0,100,200,300],n,p=[.7,.15,.1,.05]).astype(float)
eligible=rng.random(n)>0.08  # 8% applied despite ineligibility (category/min-basket)
expired=rng.random(n)<0.03
cap=0.25*basket
discount=basket*coupon_pct+basket*cashback_pct+bank_offer
leak_ineligible=np.where(~eligible,discount,0); leak_expired=np.where(expired&(discount>0),discount*0.6,0)
leak_overcap=np.maximum(discount-cap,0)
# avoid double count: leakage = max of components per order (conservative)
leakage=np.maximum.reduce([leak_ineligible,leak_expired,leak_overcap])
df=pd.DataFrame(dict(order_id=range(1,n+1),basket_inr=basket.round(2),coupon_pct=coupon_pct,cashback_pct=cashback_pct,bank_offer_inr=bank_offer,eligible=eligible,expired=expired,total_discount_inr=discount.round(2),discount_cap_inr=cap.round(2),leakage_inr=leakage.round(2)))
df["discount_pct_of_basket"]=(df.total_discount_inr/df.basket_inr*100).round(2)
df.to_csv("outputs/simulated_orders.csv",index=False)
reasons=pd.DataFrame([
 dict(reason="Ineligible coupon applied",orders=int((~eligible&(discount>0)).sum()),leakage_inr=round(float(leak_ineligible.sum()),2)),
 dict(reason="Expired offer honoured (60% counted)",orders=int((expired&(discount>0)).sum()),leakage_inr=round(float(leak_expired.sum()),2)),
 dict(reason="Stacking above 25% cap",orders=int((leak_overcap>0).sum()),leakage_inr=round(float(leak_overcap.sum()),2))])
reasons.to_csv("outputs/simulated_leakage_by_reason.csv",index=False)
# Scenario: pre-checkout rules engine blocks 85% of leakage, conversion cost assumed 0.4% of GMV margin-neutral
recovered=leakage.sum()*0.85
metrics=dict(orders=n,gmv_inr=int(basket.sum()),total_discount_inr=int(discount.sum()),leakage_inr=int(leakage.sum()),leakage_pct_of_discount=round(float(leakage.sum()/discount.sum()*100),2),leakage_pct_of_gmv=round(float(leakage.sum()/basket.sum()*100),2),orders_with_leakage=int((leakage>0).sum()),orders_over_cap=int((leak_overcap>0).sum()),ineligible_orders=int((~eligible&(discount>0)).sum()),recovered_at_85pct_block_inr=int(recovered),avg_discount_pct=round(float((discount/basket).mean()*100),2))
json.dump(metrics,open("outputs/simulated_metrics.json","w"),indent=2); print(json.dumps(metrics,indent=2))
