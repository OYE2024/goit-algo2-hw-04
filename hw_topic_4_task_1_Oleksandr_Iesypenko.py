import networkx as nx

def solve_logistics_network():
    # Create a directed graph
    G = nx.DiGraph()

    # Add edges along with their capacities
    edges = [
        ('terminal_1', 'warehouse_1', 25),
        ('terminal_1', 'warehouse_2', 20),
        ('terminal_1', 'warehouse_3', 15),
        ('terminal_2', 'warehouse_3', 15),
        ('terminal_2', 'warehouse_4', 30),
        ('terminal_2', 'warehouse_2', 10),
        ('warehouse_1', 'store_1', 15),
        ('warehouse_1', 'store_2', 10),
        ('warehouse_1', 'store_3', 20),
        ('warehouse_2', 'store_4', 15),
        ('warehouse_2', 'store_5', 10),
        ('warehouse_2', 'store_6', 25),
        ('warehouse_3', 'store_7', 20),
        ('warehouse_3', 'store_8', 15),
        ('warehouse_3', 'store_9', 10),
        ('warehouse_4', 'store_10', 20),
        ('warehouse_4', 'store_11', 10),
        ('warehouse_4', 'store_12', 15),
        ('warehouse_4', 'store_13', 5),
        ('warehouse_4', 'store_14', 10)
    ]

    for u, v, capacity in edges:
        G.add_edge(u, v, capacity=capacity)

    # Define source and sink
    source = 'SUPER_SOURCE'
    sink = 'SUPER_SINK'

    # Connect super source to terminals
    G.add_edge(source, 'terminal_1', capacity=60)
    G.add_edge(source, 'terminal_2', capacity=55)

    # Connect stores to super sink
    stores = [f'store_{i}' for i in range(1, 15)]
    for store in stores:
        G.add_edge(store, sink, capacity=float('inf')) 

    # Compute the maximum flow
    flow_value, flow_dict = nx.maximum_flow(G, source, sink, flow_func=nx.algorithms.flow.edmonds_karp)

    print('\n---- LOGISTICS REPORT ---- \n')

    print(f"Maximum flow from {source} to {sink}: {flow_value}")
    print("\nFlow distribution:")
    for u in flow_dict:
        for v in flow_dict[u]:
            if flow_dict[u][v] > 0 and u != source and v != sink:
                print(f"{u} -> {v}: {flow_dict[u][v]}")

    print('\n--- Analysis of deliveries to stores ---')
    for u, v, cap in edges:
        if v.startswith('store'):
            actual = flow_dict[u][v]
            if actual == 0:
                print(f"{v:8} | Didn't receive anything (ordered: {cap})")
            elif actual < cap:
                print(f"{v:8} | Partial: {actual}/{cap} (deficit: {cap - actual})")
            else:
                print(f"{v:8} | Full: {actual}/{cap}")
    print('\n--- Analysis of bottlenecks (warehouses) ---')
    warehouses = ['warehouse_1', 'warehouse_2', 'warehouse_3', 'warehouse_4']
    for wh in warehouses:
        inbound = sum(flow_dict[prev][wh] for prev in G.predecessors(wh) if prev != source)
        outbound = sum(flow_dict[wh][nxt] for nxt in G.successors(wh) if nxt != sink)
        
        potential = sum(G[prev][wh]['capacity'] - flow_dict[prev][wh] for prev in G.predecessors(wh) if prev != source)
        
        if potential == 0:
            print(f"{wh:11} | CRITICAL BOTTLENECK: Loaded at 100%")
        else:
            print(f"{wh:11} | HAS RESERVE: Could accept another {potential} units.")

solve_logistics_network()

