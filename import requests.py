import requests
import spacy
import networkx as nx
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('TkAgg')
# Load NLP model
nlp = spacy.load("en_core_web_sm")

# ----------------------------------
# STEP 1: Fetch Research Abstracts
# ----------------------------------
def fetch_data(query, limit=5):
    url = f"https://api.semanticscholar.org/graph/v1/paper/search?query={query}&limit={limit}&fields=abstract,title"
    response = requests.get(url)
    data = response.json()

    abstracts = []
    for paper in data.get("data", []):
        if paper.get("abstract"):
            abstracts.append(paper["abstract"])

    return abstracts

# ----------------------------------
# STEP 2: Extract Entities
# ----------------------------------
def extract_entities(text):
    doc = nlp(text)
    entities = []

    for token in doc:
        if token.pos_ in ["NOUN", "PROPN"] and len(token.text) > 3:
            entities.append(token.text.lower())

    return list(set(entities))

# ----------------------------------
# STEP 3: Build Knowledge Graph
# ----------------------------------
def build_graph(abstracts):
    G = nx.Graph()
    for abstract in abstracts:
        ents = extract_entities(abstract)

        for i in range(len(ents)):
            for j in range(i + 1, len(ents)):
                G.add_edge(ents[i], ents[j])

    return G

# ----------------------------------
# STEP 4: Find Gaps
# ----------------------------------
def find_gaps(G):
    nodes = list(G.nodes())
    gaps = []

    for i in range(len(nodes)):
        for j in range(i + 1, len(nodes)):
            if not G.has_edge(nodes[i], nodes[j]):
                gaps.append((nodes[i], nodes[j]))

    return gaps[:5]

# ----------------------------------
# STEP 5: Generate Hypotheses
# ----------------------------------
def generate_hypotheses(gaps):
    hypotheses = []

    for a, b in gaps:
        h = f"If '{a}' is related to '{b}', it may lead to a new scientific discovery."
        hypotheses.append(h)

    return hypotheses

# ----------------------------------
# STEP 6: Score Hypotheses
# ----------------------------------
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
# ----------------------------------
# STEP 7: Visualize Graph
# ----------------------------------
def visualize_graph(G):
    if len(G.nodes()) == 0:
        print("Graph is empty. No data to display.")
        return

    plt.figure(figsize=(8,6))
    nx.draw(G, with_labels=True)
    plt.show()
# ----------------------------------
# MAIN FUNCTION
# ----------------------------------
def main():
    query = input("Enter research topic: ")

    print("\nFetching abstracts...")
    abstracts = fetch_data(query)

    print("Building knowledge graph...")
    graph = build_graph(abstracts)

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

# Run program
if __name__ == "__main__":
    main()