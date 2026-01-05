"""Muunna Jupyter Notebook HTML-muotoon."""
import subprocess
import sys

notebook = "ML_Model_Comparison_vol2.ipynb"
output = "ML_Model_Comparison_Report"

print(f"Muunnetaan {notebook} -> {output}.html...")

try:
    result = subprocess.run(
        [sys.executable, "-m", "jupyter", "nbconvert", "--to", "html", notebook, "--output", output],
        capture_output=True,
        text=True,
        timeout=120
    )
    print(result.stdout)
    if result.returncode == 0:
        print(f"\nValmis! Tiedosto: {output}.html")
    else:
        print(f"Virhe: {result.stderr}")
except Exception as e:
    print(f"Virhe: {e}")
