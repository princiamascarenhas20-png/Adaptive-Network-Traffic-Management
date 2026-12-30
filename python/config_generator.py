from pathlib import Path


def generate_config():
    # Find the main project folder
    project_folder = Path(__file__).resolve().parent.parent

    # Configuration file location
    config_file = project_folder / "configs" / "run_config.txt"

    # Project configuration settings
    settings = {
        "scenario_id": "S1",
        "simulation_time": "100",
        "random_seed": "1",
        "monitor_interval": "1.0",

        "path_A_capacity_mbps": "10",
        "path_A_delay_ms": "10",
        "path_B_capacity_mbps": "8",
        "path_B_delay_ms": "20",
        "path_C_capacity_mbps": "6",
        "path_C_delay_ms": "40",

        "total_flows": "20",
        "time_critical_flows": "4",
        "normal_flows": "16",

        "warning_threshold": "0.70",
        "critical_threshold": "0.85",
        "recovery_threshold": "0.65",

        "routing_mode": "ADAPTIVE",
        "enable_prediction": "true",
        "enable_verification": "true",
        "enable_rollback": "true",
        "verification_window_seconds": "5",
    }

    # Convert settings into key=value format
    content = "\n".join(
        f"{key}={value}" for key, value in settings.items()
    )

    # Write the configuration file
    config_file.parent.mkdir(parents=True, exist_ok=True)
    config_file.write_text(content + "\n", encoding="utf-8")

    print("Configuration file generated successfully!")
    print(f"Saved at: {config_file}")


if __name__ == "__main__":
    generate_config()