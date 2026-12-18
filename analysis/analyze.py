import pandas as pd, numpy as np, json, pathlib, math
import os
src=pathlib.Path(os.environ.get("BUTTON_BEAR_SOURCE","source"))  # unzip Button_Bear_Case_Files.zip here, or set BUTTON_BEAR_SOURCE
orders=pd.read_csv(src/"orders.csv"); items=pd.read_csv(src/"order_items.csv")
monthly=pd.read_csv(src/"monthly_actuals.csv"); budget=pd.read_csv(src/"budget.csv")
print("orders",len(orders),"unique",orders.order_id.nunique(),"items",len(items))
# reconcile monthly from orders + marketing/overhead from monthly
g=orders.groupby("month").agg(orders=("order_id","count"),units=("units","sum"),gross=("gross_product_sales","sum"),discount=("discount_amount","sum"),net=("net_product_sales","sum"),ship_rev=("customer_shipping_revenue","sum"),rev=("total_revenue","sum"),prod=("product_cost","sum"),ship_cost=("shipping_fulfilment_cost","sum"),remote=("remote_zone_cost",lambda s:(s>0).mean()))
print(g.round(3).to_string())
print("\nmonthly check diff")
m=monthly.set_index("month")
for c,cc in [("orders","orders"),("units","units"),("gross","gross_product_sales"),("discount","discount_amount"),("rev","total_revenue"),("prod","product_cost"),("ship_cost","shipping_fulfilment_cost")]:
    print(c, (g[c]-m[cc]).abs().max())
# items reconcile
gi=items.groupby("month").agg(units=("quantity","sum"),gross=("gross_line_sales","sum"),disc=("line_discount","sum"),prod=("line_product_cost","sum"))
print(gi)
# baskets: pivot qty per order
piv=items.pivot_table(index=["order_id","month"],columns="sku",values="quantity",aggfunc="sum",fill_value=0).reset_index()
for s in ["POCKET","CLASSIC","BEDTIME"]:
    if s not in piv: piv[s]=0
piv["basket"]=piv.apply(lambda r:"+".join([f"{int(r[s])} {s}" for s in ["POCKET","CLASSIC","BEDTIME"] if r[s]>0]),axis=1)
for period,df in [("Apr-Jun",piv[piv.month<="2026-06"]),("Q3",piv[piv.month>="2026-07"]),("Sep",piv[piv.month=="2026-09"])]:
    print("\n",period,len(df))
    print((df.basket.value_counts(normalize=True)*100).round(2).to_string())
    print(df[["POCKET","CLASSIC","BEDTIME"]].sum().to_dict(), "units/order",df[["POCKET","CLASSIC","BEDTIME"]].sum().sum()/len(df))
# Q3 budget vs actual
q3a=monthly[monthly.month>="2026-07"].sum(numeric_only=True); q3b=budget.sum(numeric_only=True)
print("\nQ3 actual\n",q3a.to_string()); print("\nQ3 budget\n",q3b.to_string())
# variance bridge: volume at budget profit/order? decompose properly
# Budget per order: rev35, prod14.12, ship5, mkt6, overhead fixed total18k
# Actual profit 5536.5 budget31400 diff -25863.5
# Bridge components: extra 1000 orders at budget contribution before fixed? Budget contrib/order before overhead =35-14.12-5-6=9.88 => +9880
# Then actual vs scaled budget (6000 orders): gross mix/price: actual gross206665 vs budget gross/order35*6000=210000 => -3335
# discount -20666.5 ; ship rev 0 ; product cost actual84462 vs14.12*6000=84720 => +258 saving (mix)
# shipping cost 39000 vs5*6000=30000 => -9000 (unit cost 6.5 vs5)
# marketing39000 vs6*6000=36000 => -3000 ; overhead same. Sum:9880-3335-20666.5+258-9000-3000=-25863.5
print("bridge check",9880-3335-20666.5+258-9000-3000)
# shipping volume/unit: (6000-5000)*5=5000 volume, 6000*(6.5-5)=9000 unit
# marketing volume/unit similarly 6000 +3000
# product cost volume 14120, mix -258
# Q3 basket economics exact for forecast: use Q3 basket shares
q3=piv[piv.month>="2026-07"].copy()
basket=q3.groupby("basket").agg(orders=("order_id","count"),pocket=("POCKET","sum"),classic=("CLASSIC","sum"),bedtime=("BEDTIME","sum")).reset_index()
price={"POCKET":20,"CLASSIC":35,"BEDTIME":50}; cost={"POCKET":8,"CLASSIC":14,"BEDTIME":22}
# per basket order averages (each basket type uniform)
rows=[]
for _,r in basket.iterrows():
    n=r.orders; units={"POCKET":r.pocket/n,"CLASSIC":r.classic/n,"BEDTIME":r.bedtime/n}
    gross=sum(units[s]*price[s] for s in price); prod=sum(units[s]*cost[s] for s in price)
    rows.append({**r.to_dict(),"share":n/len(q3),"gross_per_order":gross,"prod_per_order":prod,"units_per_order":sum(units.values())})
basket=pd.DataFrame(rows); print("\nBasket Q3\n",basket.to_string())
basket.to_csv("q3_baskets.csv",index=False)
avg_gross=(basket.share*basket.gross_per_order).sum(); avg_prod=(basket.share*basket.prod_per_order).sum()
pay_share=basket.loc[basket.gross_per_order<45,"share"].sum()
print(f"avg gross {avg_gross:.6f} avg prod {avg_prod:.6f} pay ship share {pay_share:.6f} ship rev/order B {pay_share*4.95:.6f}")
print("units per order by sku", {s:(basket.share*basket[s.lower()]/basket.orders).sum() for s in price})
# forecast function
def forecast(scenario):
    # scenario dict: A orders, reset change, bundle share, surcharge, remote
    ship=4.5+scenario["surcharge"]+0.7+scenario["remote"]*1.0
    out={}
    # A
    for opt in ["A","B","C"]:
        if opt=="A":
            n=scenario["orders_A"]; rev_per=avg_gross*0.9; prod_per=avg_prod; ship_per=ship; bundles=0
        elif opt=="B":
            n=scenario["orders_A"]*(1+scenario["reset_change"]); rev_per=avg_gross+pay_share*4.95; prod_per=avg_prod; ship_per=ship; bundles=0
        else:
            n=scenario["orders_A"]*(1+scenario["reset_change"]); bs=scenario["bundle_share"]; bundles=n*bs
            # non-bundle proportional baskets
            rev_per=(1-bs)*(avg_gross+pay_share*4.95)+bs*49
            prod_per=(1-bs)*avg_prod+bs*(22+0.5)
            ship_per=ship  # packaging in prod
        profit=n*(rev_per-prod_per-ship_per)-45000-18000
        # units
        units_per={s:(basket.share*basket[s.lower()]/basket.orders).sum() for s in price}
        if opt=="C":
            bs=scenario["bundle_share"]
            units={s:n*((1-bs)*units_per[s]+bs*(1 if s in("POCKET","CLASSIC") else 0)) for s in price}
        else:
            units={s:n*units_per[s] for s in price}
        out[opt]={"orders":n,"bundles":bundles,"rev_per_order":rev_per,"prod_per_order":prod_per,"ship_cost_per_order":ship_per,"contrib_per_order":rev_per-prod_per-ship_per,"revenue":n*rev_per,"profit":profit,"units":units}
    return out
scenarios={
 "planning":{"orders_A":7200,"reset_change":-0.10,"bundle_share":0.15,"surcharge":1.5,"remote":0.27},
 "downside":{"orders_A":5760,"reset_change":-0.25,"bundle_share":0.0,"surcharge":2.0,"remote":0.35},
 "upside":{"orders_A":8640,"reset_change":0.05,"bundle_share":0.35,"surcharge":1.0,"remote":0.20},
}
res={k:forecast(v) for k,v in scenarios.items()}
for k,v in res.items():
    print("\n",k)
    for opt,d in v.items(): print(opt, {kk:(round(vv,2) if isinstance(vv,float) else vv) for kk,vv in d.items() if kk!="units"}, {s:round(u,1) for s,u in d["units"].items()})
# cannibalization: C planning bundles=972. If fraction x of bundles replace full-price pair instead of proportional mix, delta vs proportional?
# Proportional replaced basket contrib B: rev avg+ship -prod -shipcost. Pair contrib 55-22-ship. Bundle contrib 49-22.5-ship.
ship=6.97
contrib_B=avg_gross+pay_share*4.95-avg_prod-ship
contrib_bundle=49-22.5-ship
contrib_pair=55-22-ship
print(f"\ncontrib B avg {contrib_B:.4f} bundle {contrib_bundle:.4f} pair {contrib_pair:.4f} bundle advantage per bundle vs proportional {contrib_bundle-contrib_B:.4f}")
bundles=res["planning"]["C"]["bundles"]; advantage=res["planning"]["C"]["profit"]-res["planning"]["B"]["profit"]
print("C-B planning",advantage,"bundles",bundles)
# if x share cannibalize pair, rest proportional: delta per bundle = (1-x)*(bundle-Bavg)+x*(bundle-pair); break-even
a=contrib_bundle-contrib_B; b=contrib_bundle-contrib_pair
print("break-even cannibalization share", a/(a-b))
# all cannibalize
print("C profit if all bundles replace pair", res["planning"]["B"]["profit"]+bundles*b)
print("C profit if all replace 1 Pocket", res["planning"]["B"]["profit"]+bundles*(contrib_bundle-(20+4.95-8-ship)))
print("C profit if all replace 1 Classic", res["planning"]["B"]["profit"]+bundles*(contrib_bundle-(35+4.95-14-ship)))
# break-even reset order drop B vs A planning, and B profit zero
# B profit =7200*(1+d)*contrib_B-63000 ; set = A profit ; set=0
print("B break-even vs A reset change", (res["planning"]["A"]["profit"]+63000)/(7200*contrib_B)-1)
print("B zero profit reset change", 63000/(7200*contrib_B)-1)
# inventory planning B/C: demand units, opening, shortfall, order rounded MOQ500 inc100 to cover shortfall (ceil to 100, min500 if >0)
opening={"POCKET":2500,"CLASSIC":1800,"BEDTIME":650}
for scen in scenarios:
 for opt in ["A","B","C"]:
    units=res[scen][opt]["units"]; purch={}
    for s in price:
        short=max(0,units[s]-opening[s]); purch[s]=0 if short==0 else max(500,math.ceil(short/100)*100)
    print(scen,opt,"demand",{s:round(units[s]) for s in price},"purchase",purch,"cost",sum(purch[s]*cost[s] for s in price),"deposit",sum(purch[s]*cost[s] for s in price)/2,"ending",{s:round(opening[s]+purch[s]-units[s]) for s in price})
# monthly timing planning: A orders 2200/2400/2600; B/C *0.9 ; units per month proportional; cumulative demand by Nov15 approx Oct + half Nov
units_per={s:(basket.share*basket[s.lower()]/basket.orders).sum() for s in price}
for opt,mult,bs in [("A",1,0),("B",0.9,0),("C",0.9,0.15)]:
    monthly_orders=[2200*mult,2400*mult,2600*mult]
    print("\nTiming",opt)
    cum={s:0 for s in price}
    for i,n in enumerate(monthly_orders):
        for s in price:
            up=(1-bs)*units_per[s]+bs*(1 if s in("POCKET","CLASSIC") else 0) if opt=="C" else units_per[s]
            cum[s]+=n*up
        print(i+10,"cum demand",{s:round(cum[s]) for s in price},"stock left",{s:round(opening[s]-cum[s]) for s in price})
    # by Nov15
    cum15={s:0 for s in price}
    for s in price:
        up=(1-bs)*units_per[s]+bs*(1 if s in("POCKET","CLASSIC") else 0) if opt=="C" else units_per[s]
        cum15[s]=(monthly_orders[0]+monthly_orders[1]/2)*up
    print("by Nov15 stock left",{s:round(opening[s]-cum15[s]) for s in price})
# marketing / channel
print("\nmarketing"); print(pd.read_csv(src/"marketing_attribution.csv").to_string())
print("\ncompetitors delivered")
comp=pd.read_csv(src/"competitor_snapshots.csv"); comp["delivered"]=comp.merchandise_price_usd+comp.shipping_fee_usd; print(comp.to_string())
# Apr-Jun vs Q3 per order
for label,df in [("Apr-Jun",monthly[monthly.month<='2026-06']),("Q3",monthly[monthly.month>='2026-07'])]:
    s=df.sum(numeric_only=True); print(label,"orders",s.orders,"profit",s.operating_profit,"profit/order",s.operating_profit/s.orders,"rev/order",s.total_revenue/s.orders,"units/order",s.units/s.orders,"shipcost/order",s.shipping_fulfilment_cost/s.orders,"marketing/order",s.marketing/s.orders)
json.dump({"avg_gross":avg_gross,"avg_prod":avg_prod,"pay_share":pay_share,"scenarios":res},open("results.json","w"),indent=2)
