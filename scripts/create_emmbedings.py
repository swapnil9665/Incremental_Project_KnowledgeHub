# Script for ingestion in Chroma DB
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))  # project root

from src.ingestion.ingest import run_ingestion

if __name__ == "__main__":
    run_ingestion()