"""Tests for data pipeline."""
import pytest
from src.pipeline import Pipeline, PipelineResult
from src.anomaly_detector import AnomalyDetector, Anomaly


def test_pipeline_creation():
    p = Pipeline("test")
    p.add_source("data.csv")
    p.add_transform("normalize")
    p.add_sink("output.csv")
    assert len(p.steps) == 3


def test_pipeline_dry_run():
    p = Pipeline("test")
    p.add_source("data.csv")
    result = p.run(dry_run=True)
    assert result.success
    assert result.rows_processed == 0


def test_anomaly_detection():
    data = [{"value": 10}, {"value": 12}, {"value": 11}, {"value": 100}, {"value": 9}]
    detector = AnomalyDetector(sensitivity=2.0)
    anomalies = detector.detect(data, columns=["value"])
    assert len(anomalies) >= 1
    assert anomalies[0].value == 100


def test_empty_data():
    detector = AnomalyDetector()
    assert detector.detect([]) == []
