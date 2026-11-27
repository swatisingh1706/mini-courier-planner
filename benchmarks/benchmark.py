import csv, random, time, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from src.parcel_manager import load_parcels
from src.merge_sort import merge_sort_parcels
from src.knapsack import knapsack_select
from src.graph import WeightedGraph
from src.dijkstra import dijkstra
from src.tsp import nearest_neighbor_tsp

def avg_ms(fn,repeats=3):
    values=[]
    for _ in range(repeats):
        start=time.perf_counter(); fn(); values.append((time.perf_counter()-start)*1000)
    return sum(values)/len(values)

def make_parcels(n):
    rng=random.Random(42)
    return load_parcels([{"parcel_id":f"P{i}","weight":rng.randint(1,10),
        "priority":rng.randint(1,5),"deadline":f"{rng.randint(8,17):02d}:00",
        "value":rng.randint(10,100),"destination":f"D{rng.randint(1,20)}"} for i in range(n)])

def make_graph(k):
    g=WeightedGraph(); vs=["Depot"]+[f"D{i}" for i in range(1,k+1)]
    for v in vs: g.add_vertex(v)
    for i in range(len(vs)-1): g.add_edge(vs[i],vs[i+1],2+i%5)
    for i in range(len(vs)-2): g.add_edge(vs[i],vs[i+2],4+i%4)
    return g,vs

def run():
    rows=[]
    for n in [10,50,100,250,500]:
        parcels=make_parcels(n)
        rows.append(("Merge Sort",n,avg_ms(lambda:merge_sort_parcels(parcels))))
        rows.append(("0/1 Knapsack",n,avg_ms(lambda:knapsack_select(parcels,100))))
    for k in [5,10,20,30,40]:
        g,vs=make_graph(k)
        rows.append(("Dijkstra",k+1,avg_ms(lambda:dijkstra(g,"Depot"))))
        matrix={}
        for s in vs:
            d,_=dijkstra(g,s); matrix[s]={v:d[v] for v in vs}
        rows.append(("Nearest Neighbor TSP",k,avg_ms(lambda:nearest_neighbor_tsp(matrix,"Depot"))))
    out=ROOT/"benchmarks"/"results.csv"
    with out.open("w",newline="",encoding="utf-8") as f:
        w=csv.writer(f); w.writerow(["component","input_size","average_time_ms"]); w.writerows(rows)
    print("Saved measured results:",out)
    try:
        import matplotlib.pyplot as plt
        chart=ROOT/"benchmarks"/"charts"; chart.mkdir(exist_ok=True)
        for name in sorted({r[0] for r in rows}):
            subset=[r for r in rows if r[0]==name]
            plt.figure(); plt.plot([r[1] for r in subset],[r[2] for r in subset],marker="o")
            plt.xlabel("Input size"); plt.ylabel("Average runtime (ms)"); plt.title(name+" Runtime")
            plt.grid(True); plt.savefig(chart/(name.lower().replace(" ","_").replace("/","_")+".png"),dpi=160); plt.close()
        print("Charts saved in",chart)
    except ImportError:
        print("Install matplotlib to generate charts; CSV is available.")
if __name__=="__main__": run()
