import csv
from pathlib import Path


def calculate_average(values):
    if not values:
        return 0

    return sum(values) / len(values)
def calculate_total(values):
        return sum(values)


def analyse_flow_metrics():
    # Locate the flow metrics CSV file
    project_folder = Path(__file__).resolve().parent.parent
    csv_file = project_folder / "results" / "flow_metrics.csv"

    if not csv_file.exists():
        print("Flow metrics file not found!")
        print("Run the ns-3 simulation first.")
        return

    delays = []
    throughputs = []
    packet_losses = []

    # Read the CSV file
    with csv_file.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            delays.append(float(row["delay_ms"]))
            throughputs.append(float(row["throughput_mbps"]))
            packet_losses.append(float(row["packet_loss_rate"]))

    # Calculate average values
    average_delay = calculate_average(delays)
    average_throughput = calculate_average(throughputs)
    average_packet_loss = calculate_average(packet_losses)

    # Display results
    print("\nNetwork Performance Results")
    print("---------------------------")
    print(f"Average Delay: {average_delay:.2f} ms")
    print(f"Average Throughput: {average_throughput:.2f} Mbps")
    print(f"Average Packet Loss: {average_packet_loss:.2%}")


if __name__ == "__main__":
    analyse_flow_metrics()