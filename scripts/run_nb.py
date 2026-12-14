"""usage: run_nb.py notebook.ipynb datadir rundir outjson"""
import sys, os, json, io, re, contextlib, traceback, warnings
warnings.filterwarnings("ignore")
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd, numpy as np
nb_path, data_dir, run_dir, out = sys.argv[1:5]
os.chdir(run_dir)
_read = pd.read_csv
def read_csv(p, *a, **k):
    if isinstance(p, str) and not os.path.isabs(p):
        p = os.path.join(data_dir, p)
    return _read(p, *a, **k)
pd.read_csv = read_csv
pd.set_option("display.width", 200)
plt.show = lambda *a, **k: plt.close("all")
def display(*objs):
    for o in objs:
        o = getattr(o, "data", o)   # Styler -> DataFrame
        print(o.to_string() if hasattr(o, "to_string") else repr(o))
ns = {"display": display, "__name__": "__main__"}
FIX = {"roc_auc_score": "from sklearn.metrics import roc_auc_score", "dup": "dup = drop",
       "np": "import numpy as np", "pd": "import pandas as pd", "plt": "import matplotlib.pyplot as plt"}
nb = json.load(open(nb_path, encoding="utf-8"))
res = []
for i, c in enumerate(nb["cells"]):
    if c["cell_type"] != "code": continue
    src = "".join(c["source"])
    src = "\n".join(l for l in src.split("\n")
                    if not re.match(r"\s*(from google\.colab|drive\.mount|os\.chdir|[!%])", l))
    saved = ""
    for o in c.get("outputs", []):
        if o.get("output_type") == "stream": saved += "".join(o.get("text", ""))
        elif "data" in o: saved += "".join(o["data"].get("text/plain", "")) + "\n"
    fixes, err = [], None
    for attempt in range(4):
        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf):
                exec(compile(src, f"cell{i}", "exec"), ns)
            err = None
            break
        except NameError as e:
            err = str(e); name = e.name
            if name in FIX:
                exec(FIX[name], ns); fixes.append(f"{err} -> {FIX[name]}")
                continue
            break
        except Exception as e:
            err = f"{type(e).__name__}: {e}"; break
    res.append({"cell": i, "fixes": fixes, "error": err, "new": buf.getvalue(), "saved": saved})
    plt.close("all")
json.dump(res, open(out, "w", encoding="utf-8"), ensure_ascii=False)
print(os.path.basename(nb_path), "code cells", len(res), "| errors", sum(bool(r["error"]) for r in res), "| needed fixes", sum(bool(r["fixes"]) for r in res))
for r in res:
    if r["error"] or r["fixes"]: print("  cell", r["cell"], r["fixes"], r["error"] or "")
