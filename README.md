# mimo-data-pipeline

Scalable data processing pipeline with MiMo-powered intelligent transformation, validation, and anomaly detection

## Overview

This project leverages Xiaomi MiMo reasoning models to provide intelligent data processing and anomaly detection. Built with Claude Code as the primary development agent, it demonstrates practical applications of chain-of-thought reasoning for software engineering tasks.

## Features

- **Schema Inference** — Automatically detect and validate data schemas using MiMo reasoning
- **Anomaly Detection** — Identify outliers and data quality issues with chain-of-thought analysis
- **Smart Transformations** — Natural language to transformation code generation
- **Pipeline Orchestration** — DAG-based pipeline execution with dependency resolution
- **Multi-format Support** — CSV, JSON, Parquet, SQL databases, APIs

## Quick Start

```python
from mimo_pipeline import Pipeline, MiMoTransform

pipeline = Pipeline("sales_etl")
pipeline.add_source("postgres://db/sales")
pipeline.add_transform(MiMoTransform("normalize dates and currencies"))
pipeline.add_validation(schema="auto")
pipeline.add_sink("s3://warehouse/sales/")
pipeline.run()
```

## Installation

```bash
git clone https://github.com/0xHenz/mimo-data-pipeline.git
cd mimo-data-pipeline
pip install -r requirements.txt
```

## Usage

```python
from src import *
# See examples/ directory for detailed usage
```

## Tech Stack

- **Reasoning Engine**: Xiaomi MiMo (7B-RL / 8x7B)
- **Development Agent**: Claude Code
- **Language**: Python 3.11+
- **Testing**: pytest

## Project Structure

```
mimo-data-pipeline/
├── src/
│   ├── __init__.py
│   └── engine.py
├── tests/
│   └── test_engine.py
├── requirements.txt
├── pyproject.toml
└── README.md
```

## License

MIT
