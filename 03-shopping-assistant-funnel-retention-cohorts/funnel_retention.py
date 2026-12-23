"""Fixed-seed simulated shopping-assistant funnel/retention. NOT Save8 data."""
import numpy as np, pandas as pd, json, os
rng=np.random.default_rng(123); os.makedirs("outputs",exist_ok=True)
n=20000
channel=rng.choice(["Organic","Paid","Referral","Social"],n,p=[.4,.3,.15,.15])
intent=rng.choice(["Price check","Coupon hunt","Product discovery"],n,p=[.45,.35,.20])
base={"Organic":.62,"Paid":.48,"Referral":.70,"Social":.44}
p_compare=np.array([base[c] for c in channel]) + np.where(intent=="Price check",.08,-.03)
compared=rng.random(n)<np.clip(p_compare,0,1)
clicked=compared&(rng.random(n)<0.58)
purchased=clicked&(rng.random(n)<0.34)
repeat30=purchased&(rng.random(n)<np.where(intent=="Coupon hunt",.46,.34)) | (compared&~purchased&(rng.random(n)<0.18))
alert_optin=rng.random(n)<0.28
repeat30=repeat30 | (alert_optin&compared&(rng.random(n)<0.22))
df=pd.DataFrame(dict(user_id=range(1,n+1),channel=channel,intent=intent,compared=compared,clicked_out=clicked,purchased=purchased,alert_optin=alert_optin,repeat_30d=repeat30))
df.to_csv("outputs/simulated_users.csv",index=False)
funnel=pd.DataFrame([dict(stage=s,users=int(df[c].sum()),pct_of_signups=round(float(df[c].mean()*100),2)) for s,c in [("Signup","user_id"),("Compared prices","compared"),("Clicked to store","clicked_out"),("Purchased","purchased"),("Repeat use 30d","repeat_30d")]])
funnel.loc[0,"users"]=n; funnel.loc[0,"pct_of_signups"]=100.0
funnel.to_csv("outputs/simulated_funnel.csv",index=False)
seg=df.groupby(["channel","intent"]).agg(users=("user_id","count"),compare_rate=("compared","mean"),purchase_rate=("purchased","mean"),repeat_rate=("repeat_30d","mean")).round(4).reset_index()
seg.to_csv("outputs/simulated_segment_cohorts.csv",index=False)
alert=df[df.alert_optin]; noalert=df[~df.alert_optin]
# Scenario: lift alert opt-in from current to 45% among comparers, applying observed repeat gap (associational, labelled)
gap=float(alert.repeat_30d.mean()-noalert.repeat_30d.mean())
extra_repeat=int(n*0.45*gap)  # illustrative upper-bound style scenario on all signups
metrics=dict(signups=n,compared=int(compared.sum()),compare_rate_pct=round(float(compared.mean()*100),2),clickout_rate_of_compared_pct=round(float(clicked.sum()/compared.sum()*100),2),purchase_rate_pct=round(float(purchased.mean()*100),2),purchase_of_clickout_pct=round(float(purchased.sum()/clicked.sum()*100),2),repeat_30d_pct=round(float(repeat30.mean()*100),2),alert_optin_pct=round(float(alert_optin.mean()*100),2),repeat_alert_pct=round(float(alert.repeat_30d.mean()*100),2),repeat_no_alert_pct=round(float(noalert.repeat_30d.mean()*100),2),best_channel_repeat=str(df.groupby("channel").repeat_30d.mean().idxmax()),best_channel_repeat_pct=round(float(df.groupby("channel").repeat_30d.mean().max()*100),2),paid_compare_pct=round(float(df[df.channel=="Paid"].compared.mean()*100),2),organic_compare_pct=round(float(df[df.channel=="Organic"].compared.mean()*100),2),scenario_extra_repeat_users=extra_repeat)
json.dump(metrics,open("outputs/simulated_metrics.json","w"),indent=2); print(json.dumps(metrics,indent=2))
