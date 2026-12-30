import networkx as nx


def create_network():
    # Create an empty network graph
    network = nx.DiGraph()

    # Add the three network paths
    network.add_edge("S", "A", capacity=10, delay=10)
    network.add_edge("A", "D", capacity=10, delay=10)

    network.add_edge("S", "B", capacity=8, delay=20)
    network.add_edge("B", "D", capacity=8, delay=20)

    network.add_edge("S", "C", capacity=6, delay=40)
    network.add_edge("C", "D", capacity=6, delay=40)

    return network


def find_routes(network):
    # Find all possible routes from source to destination
    routes = list(nx.all_simple_paths(network, "S", "D"))

    return routes


def main():
    network = create_network()

    routes = find_routes(network)

    print("Available network routes:")

    for route in routes:
        print(" -> ".join(route))


if __name__ == "__main__":
    main()