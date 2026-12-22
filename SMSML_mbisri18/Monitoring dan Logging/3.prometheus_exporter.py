"""Convenience launcher for the Flask inference API and its /metrics exporter.
The Prometheus metrics are registered by 7.inference.py and served at :8000/metrics.
"""
from pathlib import Path
import runpy

if __name__ == "__main__":
    runpy.run_path(str(Path(__file__).with_name("7.inference.py")), run_name="__main__")
