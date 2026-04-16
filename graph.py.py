import networkx as nx
# Create graph
G = nx.DiGraph()
# Add edges
G.add_edge("Caffeine", "Sleep")
G.add_edge("Sleep", "Memory")

# Hypothesis generation
hypotheses = []

for node in G.nodes():
    for neighbor in G.successors(node):
        for second in G.successors(neighbor):
            if not G.has_edge(node, second):
                hypotheses.append((node, second))

print("Generated Hypotheses:")
for h in hypotheses:
    print(f"{h[0]} may affect {h[1]}")