"""MiMo-powered anomaly detection for data pipelines."""
import statistics
from dataclasses import dataclass
from typing import Any


@dataclass
class Anomaly:
    column: str
    row_index: int
    value: Any
    expected_range: tuple
    confidence: float
    explanation: str


class AnomalyDetector:
    """Detect anomalies in tabular data using statistical + LLM reasoning."""

    def __init__(self, sensitivity: float = 2.0):
        self.sensitivity = sensitivity

    def detect(self, data: list[dict], columns: list[str] = None) -> list[Anomaly]:
        """Scan data for anomalies."""
        if not data:
            return []

        columns = columns or [k for k in data[0].keys() if self._is_numeric(data[0][k])]
        anomalies = []

        for col in columns:
            values = [row.get(col) for row in data if self._is_numeric(row.get(col))]
            if len(values) < 3:
                continue

            mean = statistics.mean(values)
            stdev = statistics.stdev(values) if len(values) > 1 else 0

            for i, row in enumerate(data):
                val = row.get(col)
                if not self._is_numeric(val):
                    continue
                if stdev > 0 and abs(val - mean) > self.sensitivity * stdev:
                    anomalies.append(Anomaly(
                        column=col, row_index=i, value=val,
                        expected_range=(mean - self.sensitivity * stdev,
                                       mean + self.sensitivity * stdev),
                        confidence=min(abs(val - mean) / stdev / 5, 1.0),
                        explanation=f"Value {val} is {abs(val-mean)/stdev:.1f} std devs from mean {mean:.2f}",
                    ))

        return anomalies

    @staticmethod
    def _is_numeric(val) -> bool:
        return isinstance(val, (int, float)) and not isinstance(val, bool)
