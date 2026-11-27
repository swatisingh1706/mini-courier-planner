import unittest
from src.parcel_manager import load_parcels
from src.merge_sort import merge_sort_parcels
from src.knapsack import knapsack_select
from src.graph import WeightedGraph
from src.dijkstra import dijkstra, reconstruct_path
from src.tsp import nearest_neighbor_tsp

def p(pid,w,priority,deadline,value,dest="A"):
    return {"parcel_id":pid,"weight":w,"priority":priority,"deadline":deadline,"value":value,"destination":dest}

class AlgorithmTests(unittest.TestCase):
    def test_merge_sort(self):
        items=load_parcels([p("B",2,2,"10:00",10),p("A",2,1,"10:00",10),p("C",2,1,"09:00",10)])
        self.assertEqual([x.parcel_id for x in merge_sort_parcels(items)],["C","A","B"])
    def test_knapsack(self):
        items=load_parcels([p("A",5,1,"09:00",30),p("B",8,1,"09:00",50),p("C",7,1,"09:00",40)])
        result=knapsack_select(items,12)
        self.assertEqual(result["max_value"],70)
        self.assertEqual(result["total_weight"],12)
    def test_dijkstra_path(self):
        g=WeightedGraph(); g.add_edge("A","B",4); g.add_edge("B","C",2); g.add_edge("A","C",9)
        dist,prev=dijkstra(g,"A")
        self.assertEqual(dist["C"],6)
        self.assertEqual(reconstruct_path(prev,"A","C"),["A","B","C"])
    def test_negative_edge(self):
        g=WeightedGraph()
        with self.assertRaises(ValueError): g.add_edge("A","B",-2)
    def test_tsp(self):
        m={"Depot":{"A":2,"B":5},"A":{"Depot":2,"B":3},"B":{"Depot":5,"A":3}}
        r=nearest_neighbor_tsp(m,"Depot")
        self.assertEqual(r["route"],["Depot","A","B","Depot"])
        self.assertEqual(r["total_distance"],10)
if __name__ == "__main__": unittest.main()
