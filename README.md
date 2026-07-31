
# Enterprise Data Platform

An end-to-end data platform project demonstrating full-stack data/platform

engineering: file upload validation, cloud storage, event-driven processing,

distributed transformation, and containerized deployment.

## Stack

Python, FastAPI, AWS (S3, Lambda, Glue, DynamoDB), PySpark, PostgreSQL,

Docker, Kubernetes (EKS), Terraform, GitHub Actions, pytest, Redis

## Architecture

Client uploads a file -> FastAPI validates it -> metadata stored in DynamoDB

-> file stored in S3 -> triggers Lambda -> starts a Glue job -> PySpark

transforms the data -> curated data stored in PostgreSQL -> FastAPI exposes

REST endpoints for a dashboard

## Current status

Phase 1 (local FastAPI + validation + tests) in progress. See project

roadmap for full phase breakdown.

## Run locally

\`\`\`bash

python3 -m venv venv

source venv/bin/activate

pip install -r requirements.txt

uvicorn main:app --reload

\`\`\`

Visit http://127.0.0.1:8000/docs for interactive API documentation.

## Run tests

\`\`\`bash

pytest

\`\`\`

