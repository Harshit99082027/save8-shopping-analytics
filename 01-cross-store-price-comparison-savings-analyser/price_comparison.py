"""Fixed-seed simulated cross-store price comparison. NOT Save8 data."""
import numpy as np, pandas as pd, json, os
rng=np.random.default_rng(42)
os.makedirs("outputs",exist_ok=True)
cats=["Electronics","Fashion","Beauty","Home","Grocery","Footwear"]
n_sku=900; stores=[f"Store_{i:02d}" for i in range(1,41)]
rows=[]
for sku in range(n_sku):
    cat=cats[sku%len(cats)]; base_price=float(rng.lognormal(np.log(1800),0.85))
    k=rng.integers(4,13)
    for s in rng.choice(stores,size=k,replace=False):
        markup=rng.normal(1.08,0.14); price=max(99,base_price*markup)
        delivery=float(rng.choice([0,0,49,79,99])); cashback=price*rng.choice([0,0,0.02,0.05,0.08])
        stale=rng.random()<0.09
        if stale: price*=rng.uniform(0.82,0.94)  # stale low price that fails at checkout
        rows.append(dict(sku=f"SKU{sku:04d}",category=cat,store=s,listed_price=round(price,2),delivery=delivery,cashback=round(cashback,2),landed_price=round(price+delivery-cashback,2),stale_flag=bool(stale),rating=round(float(rng.uniform(3.4,4.9)),1)))
df=pd.DataFrame(rows); df.to_csv("outputs/simulated_store_listings.csv",index=False)
g=df.groupby("sku")
summ=g.agg(category=("category","first"),stores=("store","nunique"),median_landed=("landed_price","median"),best_landed=("landed_price","min"),worst_landed=("landed_price","max"),stale_listings=("stale_flag","sum")).reset_index()
summ["saving_vs_median_pct"]=(summ.median_landed-summ.best_landed)/summ.median_landed*100
summ["spread_pct"]=(summ.worst_landed-summ.best_landed)/summ.best_landed*100
summ.to_csv("outputs/simulated_sku_savings_summary.csv",index=False)
cat=summ.groupby("category").agg(skus=("sku","count"),avg_saving_pct=("saving_vs_median_pct","mean"),median_spread_pct=("spread_pct","median")).round(2).reset_index()
cat.to_csv("outputs/simulated_category_savings.csv",index=False)
# Scenario: ranking by listed price only vs landed price, and stale filtering
idx_listed=df.loc[df.groupby("sku").listed_price.idxmin()]; idx_landed=df.loc[df.groupby("sku").landed_price.idxmin()]
extra=(idx_listed.set_index("sku").landed_price-idx_landed.set_index("sku").landed_price)
fresh=df[~df.stale_flag]; idx_fresh=fresh.loc[fresh.groupby("sku").landed_price.idxmin()]
stale_best=int(df.loc[df.groupby("sku").landed_price.idxmin()].stale_flag.sum())
metrics=dict(listings=int(len(df)),skus=int(n_sku),stores=40,avg_saving_vs_median_pct=round(float(summ.saving_vs_median_pct.mean()),2),median_spread_pct=round(float(summ.spread_pct.median()),2),skus_saving_over_15pct=int((summ.saving_vs_median_pct>15).sum()),landed_ranking_extra_saving_per_sku_inr=round(float(extra.mean()),2),landed_ranking_better_skus=int((extra>0.01).sum()),stale_best_price_skus=stale_best,stale_share_pct=round(float(df.stale_flag.mean()*100),2),top_category=str(cat.sort_values("avg_saving_pct",ascending=False).iloc[0].category),top_category_saving_pct=float(cat.sort_values("avg_saving_pct",ascending=False).iloc[0].avg_saving_pct))
json.dump(metrics,open("outputs/simulated_metrics.json","w"),indent=2); print(json.dumps(metrics,indent=2))
