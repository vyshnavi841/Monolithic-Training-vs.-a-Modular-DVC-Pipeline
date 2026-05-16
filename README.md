# ML Pipeline DVC Project

This project demonstrates the transition from a monolithic ML script to a structured, modular DVC pipeline for improved reproducibility and iteration speed.

## Prerequisites
- Docker and Docker Compose

## Setup
1. Clone the repository
2. Run `docker-compose up --build -d` to build and start the container

## Running Monolithic Workflow
To run the monolithic script and generate `model.joblib` and `metrics.json`:
```bash
docker-compose run --rm app python train_monolithic.py
```

## Running DVC Pipeline
To run the DVC pipeline from end to end:
```bash
docker-compose run --rm app dvc repro
```

To test DVC caching capabilities:
```bash
docker-compose run --rm app bash test_caching.sh
```

## Experiments Tracking
To run a new experiment:
```bash
docker-compose run --rm app dvc exp run --set-param train.n_estimators=150
```

To view experiments:
```bash
docker-compose run --rm app dvc exp show --json
```
