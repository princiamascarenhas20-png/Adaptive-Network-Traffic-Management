from python.route_planner import create_network, find_routes


def test_create_network():
    network = create_network()

    # Check whether all three paths are created
    assert network.has_edge("S", "A")
    assert network.has_edge("S", "B")
    assert network.has_edge("S", "C")


def test_find_routes():
    network = create_network()
    routes = find_routes(network)

    # Check whether exactly three routes are available
    assert len(routes) == 3

    assert ["S", "A", "D"] in routes
    assert ["S", "B", "D"] in routes
    assert ["S", "C", "D"] in routes