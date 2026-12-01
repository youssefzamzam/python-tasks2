import numpy as np
def read_valid_sales(path):
    values = []
    try:
        with open(path, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                raw = line.strip()
                try:
                    value = float(raw)
                    if not value > 0:
                        raise ValueError("must be greater than zero")
                except ValueError as e:
                    print(f"Skipped line {line_number}: {raw!r} ({e})")
                else:
                    values.append(value)
    except FileNotFoundError:
        print(f"File not found: {path}")
        return np.array([], dtype=float)
    return np.array(values, dtype=float)

def calculate_statistics(values):
    if values.size == 0:
        return {
            "count":0 , "total":0.0 ,"mean":None,"minimum":None,"maximum":None
        }
    return {
        "count": int(values.size),
        "total": float(values.sum()),
        "mean": float(values.mean()),
        "minimum": float(values.min()),
        "maximum": float(values.max()),
    }

def save_report(path, statistics):
    try:
        with open(path, "w", encoding="utf-8") as file:
            for name, value in statistics.items():
                file.write(f"{name}: {value}\n")
    except OSError as e:
        print(f"Could not save report to {path!r}: {e}")
        return False
    return True
