import sys, pickle, pandas as pd, numpy as np
from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score, mean_absolute_error as mae
d, pkl = sys.argv[1], sys.argv[2]
X = pd.concat([pd.read_csv(f"{d}/cmp_{s}_X.csv.gz") for s in ["train","val","test"]], ignore_index=True)
pc = [c for c in X.columns if c.endswith("PRESSURE")]
act = X[(X[pc] != 0).any(axis=1)].groupby(["WAFER_ID","STAGE"]).TIMESTAMP.agg(P0="min", P1="max").reset_index()
a = pickle.load(open(pkl,"rb"))["allw"]  # written by our own re-run
a = a.merge(act, on=["WAFER_ID","STAGE"], how="left").sort_values("START_TIME").reset_index(drop=True)
a["END"] = a.START_TIME + a.DURATION
a["P0"] = a.P0.fillna(a.START_TIME); a["P1"] = a.P1.fillna(a.END)
g = a.groupby("MODE").AVG_REMOVAL_RATE
r = lambda q: g.transform(lambda s: s.shift(1).rolling(200, min_periods=50).quantile(q))
a["LO"], a["HI"], a["MED"] = r(.05), r(.95), r(.5)
rr = a.AVG_REMOVAL_RATE
a["ANOMALY"] = np.where(a.LO.isna(), np.nan, ((rr < a.LO) | (rr > a.HI)).astype(float))
a["DEV"] = rr - a.MED

def build(start, end):
    z = a.copy()
    cols = ["DEV_lag1","DEV_mean3","ANOM_lag1","ANOM_cnt5","RR_mean3","EW"]
    for c in cols: z[c] = np.nan
    for m, gi in z.groupby("MODE"):
        ids = gi.index.to_numpy(); S = gi[start].to_numpy(); E = gi[end].to_numpy()
        dev = gi.DEV.to_numpy(); an = np.nan_to_num(gi.ANOMALY.to_numpy()); v = gi.AVG_REMOVAL_RATE.to_numpy()
        for k, i in enumerate(ids):
            av = np.arange(k) if start is None else np.flatnonzero(E[:k] <= S[k])
            if len(av) == 0: continue
            z.at[i,"DEV_lag1"] = dev[av[-1]]
            if len(av) >= 3: z.at[i,"DEV_mean3"] = dev[av[-3:]].mean(); z.at[i,"RR_mean3"] = v[av[-3:]].mean()
            z.at[i,"ANOM_lag1"] = an[av[-1]]
            if len(av) >= 5: z.at[i,"ANOM_cnt5"] = an[av[-5:]].sum()
            past = pd.Series(dev[av][~np.isnan(dev[av])])
            if len(past): z.at[i,"EW"] = past.ewm(alpha=.2, adjust=False).mean().iloc[-1]
    return z

class AsIs:  # team method: every earlier-started wafer is assumed measured
    pass
def build_team():
    z = a.copy(); b = z.ANOMALY.fillna(0); gm = z.groupby("MODE")
    z["DEV_lag1"] = gm.DEV.shift(1); z["DEV_mean3"] = gm.DEV.transform(lambda s: s.shift(1).rolling(3).mean())
    z["RR_mean3"] = gm.AVG_REMOVAL_RATE.transform(lambda s: s.shift(1).rolling(3).mean())
    z["ANOM_lag1"] = b.groupby(z.MODE).shift(1); z["ANOM_cnt5"] = b.groupby(z.MODE).transform(lambda s: s.shift(1).rolling(5).sum())
    z["EW"] = gm.DEV.transform(lambda s: s.shift(1).ewm(alpha=.2, adjust=False).mean())
    return z

FA = ["DEV_lag1","DEV_mean3","ANOM_lag1","ANOM_cnt5"]
def cost(y, al): return int(10*((~al)&(y==1)).sum() + (al&(y==0)).sum())
def evaluate(z, tag):
    dc = z.dropna(subset=FA+["ANOMALY"]); tr, va, te = [dc[dc.SPLIT==s] for s in ["train","val","test"]]
    yv, yt = va.ANOMALY.values, te.ANOMALY.values
    def pick(sv, st, grid):
        t = grid[int(np.argmin([cost(yv, sv>=t) for t in grid]))]
        al = st >= t; tp = (al&(yt==1)).sum()
        return t, tp/(yt==1).sum(), tp/al.sum(), al.mean(), cost(yt, al)
    m = LogisticRegression(class_weight="balanced", max_iter=1000).fit(tr[FA], tr.ANOMALY)
    pv, pt = m.predict_proba(va[FA])[:,1], m.predict_proba(te[FA])[:,1]
    t, rec, pre, rate, c = pick(pv, pt, np.arange(.05,.96,.01))
    print(f"\n## {tag}  (n train/val/test {len(tr)}/{len(va)}/{len(te)})")
    print(f"Logistic AUC val {roc_auc_score(yv,pv):.3f} test {roc_auc_score(yt,pt):.3f} | th {t:.2f} recall {rec:.1%} precision {pre:.1%} alarm {rate:.1%} cost {c}")
    sd = z.loc[z.SPLIT=="train","DEV"].std()
    ev, et = [np.nan_to_num(np.abs(x.EW.values/sd)) for x in (va,te)]
    k, rec, pre, rate, c = pick(ev, et, np.arange(.05,3.0,.01))
    print(f"EWMA     AUC test {roc_auc_score(yt,et):.3f} | recall {rec:.1%} precision {pre:.1%} alarm {rate:.1%} cost {c}")
    al = te.ANOM_lag1.values >= .5
    print(f"rule     recall {(al&(yt==1)).sum()/(yt==1).sum():.1%} cost {cost(yt,al)}")
    dd = z.dropna(subset=["MED","DEV_lag1","DEV_mean3"]); C = ["MED","DEV_lag1","DEV_mean3"]
    lr = LinearRegression().fit(dd[dd.SPLIT=="train"][C], dd[dd.SPLIT=="train"].DEV); x = dd[dd.SPLIT=="test"]
    print(f"RR test MAE: LR {mae(x.AVG_REMOVAL_RATE, x.MED+lr.predict(x[C])):.3f} | mean of last 3 {mae(x.AVG_REMOVAL_RATE, x.RR_mean3):.3f} | MED only {mae(x.AVG_REMOVAL_RATE, x.MED):.3f}")

for nm,(s,e) in {"record": ("START_TIME","END"), "pressure-on": ("P0","P1")}.items():
    prevE = a.groupby("MODE")[e].shift(1); ok = prevE.notna()
    ov = (a[s] < prevE)[ok]
    print(f"overlap with previous same-MODE wafer ({nm}): all {ov.mean():.1%}  test {ov[a.SPLIT[ok]=='test'].mean():.1%}")
evaluate(build_team(), "team assumption (reproduction)")
evaluate(build("START_TIME","END"), "only wafers whose record ended before this one started")
evaluate(build("P0","P1"), "only wafers whose pressure-on ended before this one's began")
