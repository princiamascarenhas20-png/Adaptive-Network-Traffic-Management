from pathlib import Path
from python.config_generator import generate_config


def test_generate_config():
    generate_config()

    project_folder = Path(__file__).resolve().parent.parent
    config_file = project_folder / "configs" / "run_config.txt"

    # Check whether the configuration file exists
    assert config_file.exists()

    # Read the configuration file
    content = config_file.read_text(encoding="utf-8")

    # Check important configuration settings
    assert "scenario_id=S1" in content
    assert "simulation_time=100" in content
    assert "routing_mode=ADAPTIVE" in content
    assert "warning_threshold=0.70" in content
    assert "critical_threshold=0.85" in content