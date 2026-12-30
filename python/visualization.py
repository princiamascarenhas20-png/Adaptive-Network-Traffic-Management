import csv
from pathlib import Path
import matplotlib.pyplot as plt


def read_flow_metrics():
    # Locate the CSV file
    project_folder = Path(__file__).resolve().parent.parent
    csv_file = project_folder / "results" / "flow_metrics.csv"

    if not csv_file.exists():
        print("Flow metrics file not found!")
        print("Run the ns-3 simulation first.")
        return None

    data = []

    # Read CSV data
    with csv_file.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            data.append(row)

    return data


def create_graphs():
    data = read_flow_metrics()

    if not data:
        return

    flow_ids = [row["flow_id"] for row in data]
    throughput = [float(row["throughput_mbps"]) for row in data]
    delay = [float(row["delay_ms"]) for row in data]
    packet_loss = [
        float(row["packet_loss_rate"]) * 100 for row in data
    ]

    # Throughput graph
    plt.figure()
    plt.bar(flow_ids, throughput)
    plt.title("Throughput per Flow")
    plt.xlabel("Flow ID")
    plt.ylabel("Throughput (Mbps)")
    plt.xticks(rotation=90)
    plt.tight_layout()
    plt.savefig("results/throughput_graph.png")
    plt.close()

    # Delay graph
    plt.figure()
    plt.bar(flow_ids, delay)
    plt.title("Delay per Flow")
    plt.xlabel("Flow ID")
    plt.ylabel("Delay (ms)")
    plt.xticks(rotation=90)
    plt.tight_layout()
    plt.savefig("results/delay_graph.png")
    plt.close()

    # Packet loss graph
    plt.figure()
    plt.bar(flow_ids, packet_loss)
    plt.title("Packet Loss per Flow")
    plt.xlabel("Flow ID")
    plt.ylabel("Packet Loss (%)")
    plt.xticks(rotation=90)
    plt.tight_layout()
    plt.savefig("results/packet_loss_graph.png")
    plt.close()

    print("All three graphs generated successfully!")


if __name__ == "__main__":
    create_graphs()