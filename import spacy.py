import spacy
import networkx as nx
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('TkAgg')
nlp = spacy.load("en_core_web_sm")

def fetch_data(query, limit=5):
    # Use static abstracts for reliable testing!
    return [
        "Cancer treatment has been improved by advanced machine learning techniques.",
        "Immunotherapy represents a new generation of cancer treatment.",
        "Deep learning has shown promise in cancer image recognition.",
        "Personalized medicine tailors cancer therapy to individual genetic information.",
        "Data analysis in oncology benefits from artificial intelligence."
    ][:limit]

def extract_entities(text):
    doc = nlp(text)
    entities = []
    for token in doc:
        if token.pos_ in ["NOUN", "PROPN"] and len(token.text) > 3:
            entities.append(token.text.lower())
    return list(set(entities))

def build_graph(abstracts):
    G = nx.Graph()
    for abstract in abstracts:
        ents = extract_entities(abstract)
        print("Entities extracted:", ents)  # Debug output
        for i in range(len(ents)):
            for j in range(i + 1, len(ents)):
                G.add_edge(ents[i], ents[j])
    return G

def find_gaps(G):
    nodes = list(G.nodes())
    gaps = []
    for i in range(len(nodes)):
        for j in range(i + 1, len(nodes)):
            if not G.has_edge(nodes[i], nodes[j]):
                gaps.append((nodes[i], nodes[j]))
    return gaps[:5]

def generate_hypotheses(gaps):
    hypotheses = []
    for a, b in gaps:
        h = f"If '{a}' is related to '{b}', it may lead to a new scientific discovery."
        hypotheses.append(h)
    return hypotheses

def score_hypotheses(hypotheses):
    results = []
    for h in hypotheses:
        novelty = len(h) % 10
        feasibility = 10 - novelty
        results.append({
            "hypothesis": h,
            "novelty": novelty,
            "feasibility": feasibility
        })
    return results

def visualize_graph(G):
    plt.figure(figsize=(10, 7))
    pos = nx.spring_layout(G, k=0.5)
    nx.draw_networkx_nodes(G, pos, node_size=2000)
    nx.draw_networkx_edges(G, pos)
    nx.draw_networkx_labels(G, pos, font_size=10)
    plt.title("Knowledge Graph Visualization")
    plt.axis('off')
    plt.show()

def main():
    query = input("Enter research topic: ")

    print("\nFetching abstracts...")
    abstracts = fetch_data(query)
    
    print("Building knowledge graph...")
    graph = build_graph(abstracts)

    print("Nodes:", len(graph.nodes()))
    print("Edges:", len(graph.edges()))

    print("Finding gaps...")
    gaps = find_gaps(graph)

    print("Generating hypotheses...")
    hypotheses = generate_hypotheses(gaps)

    print("\nTop Hypotheses:\n")
    results = score_hypotheses(hypotheses)

    for r in results:
        print("Hypothesis:", r["hypothesis"])
        print("Novelty:", r["novelty"], "| Feasibility:", r["feasibility"])
        print("-" * 50)

    print("\nShowing Knowledge Graph...")
    visualize_graph(graph)

if __name__ == "__main__":
    main()