from python.visualization import read_flow_metrics


def test_read_flow_metrics_when_file_missing():
    data = read_flow_metrics()

    assert data is None