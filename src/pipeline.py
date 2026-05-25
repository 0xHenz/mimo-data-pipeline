"""Core pipeline orchestration engine."""
from dataclasses import dataclass, field
from typing import Any, Callable
import json
from datetime import datetime


@dataclass
class PipelineStep:
    name: str
    step_type: str  # "source", "transform", "validate", "sink"
    config: dict = field(default_factory=dict)
    depends_on: list[str] = field(default_factory=list)


@dataclass
class PipelineResult:
    success: bool
    rows_processed: int
    errors: list[str] = field(default_factory=list)
    duration_ms: float = 0.0
    anomalies_detected: int = 0


class Pipeline:
    """DAG-based data pipeline with MiMo-powered transformations."""

    def __init__(self, name: str):
        self.name = name
        self.steps: list[PipelineStep] = []
        self.created_at = datetime.utcnow()

    def add_source(self, uri: str, **kwargs):
        self.steps.append(PipelineStep(
            name=f"source_{len(self.steps)}",
            step_type="source",
            config={"uri": uri, **kwargs},
        ))
        return self

    def add_transform(self, transform):
        self.steps.append(PipelineStep(
            name=f"transform_{len(self.steps)}",
            step_type="transform",
            config={"transform": transform},
        ))
        return self

    def add_validation(self, schema: str = "auto", strict: bool = True):
        self.steps.append(PipelineStep(
            name=f"validate_{len(self.steps)}",
            step_type="validate",
            config={"schema": schema, "strict": strict},
        ))
        return self

    def add_sink(self, uri: str, **kwargs):
        self.steps.append(PipelineStep(
            name=f"sink_{len(self.steps)}",
            step_type="sink",
            config={"uri": uri, **kwargs},
        ))
        return self

    def run(self, dry_run: bool = False) -> PipelineResult:
        """Execute the pipeline."""
        import time
        start = time.time()
        rows = 0
        errors = []

        for step in self._resolve_order():
            try:
                if dry_run:
                    continue
                result = self._execute_step(step)
                rows += result.get("rows", 0)
            except Exception as e:
                errors.append(f"{step.name}: {str(e)}")
                if step.step_type in ("source", "sink"):
                    break

        duration = (time.time() - start) * 1000
        return PipelineResult(
            success=len(errors) == 0,
            rows_processed=rows,
            errors=errors,
            duration_ms=duration,
        )

    def _resolve_order(self) -> list[PipelineStep]:
        """Topological sort of pipeline steps."""
        return self.steps  # Simple linear for now

    def _execute_step(self, step: PipelineStep) -> dict:
        """Execute a single pipeline step."""
        if step.step_type == "source":
            return self._read_source(step.config)
        elif step.step_type == "transform":
            return self._apply_transform(step.config)
        elif step.step_type == "validate":
            return self._validate(step.config)
        elif step.step_type == "sink":
            return self._write_sink(step.config)
        return {}

    def _read_source(self, config: dict) -> dict:
        uri = config["uri"]
        if uri.endswith(".csv"):
            import csv
            with open(uri) as f:
                rows = list(csv.DictReader(f))
            self._data = rows
            return {"rows": len(rows)}
        return {"rows": 0}

    def _apply_transform(self, config: dict) -> dict:
        return {"rows": len(getattr(self, "_data", []))}

    def _validate(self, config: dict) -> dict:
        return {"rows": len(getattr(self, "_data", []))}

    def _write_sink(self, config: dict) -> dict:
        return {"rows": len(getattr(self, "_data", []))}
