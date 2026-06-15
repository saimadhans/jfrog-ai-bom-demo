"""
AI BOM Demo App
Simulates a simple LLM-powered summarization pipeline using packages
that will be scanned for vulnerabilities and inventoried in an AI BOM.
"""

import os
import json

# HuggingFace transformers pipeline
from transformers import pipeline

# LangChain for LLM orchestration
from langchain.llms import OpenAI
from langchain.chains.summarize import load_summarize_chain
from langchain.docstore.document import Document

# Utilities
import requests
import numpy as np


MODEL_ID = os.getenv("HF_MODEL_ID", "facebook/bart-large-cnn")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

SAMPLE_TEXT = """
JFrog Xray is a universal software composition analysis (SCA) tool that
integrates with Artifactory to provide security and compliance scanning
across all your artifacts. It identifies vulnerabilities, license issues,
and operational risks — now extended to AI/ML models and their dependency
graphs through the AI BOM capability.
"""


def run_hf_summarizer(text: str) -> str:
    summarizer = pipeline("summarization", model=MODEL_ID)
    result = summarizer(text, max_length=60, min_length=20, do_sample=False)
    return result[0]["summary_text"]


def build_component_inventory() -> list[dict]:
    """Returns a minimal component inventory for demo purposes."""
    import importlib.metadata as meta
    packages = [
        "transformers", "langchain", "torch", "Pillow",
        "aiohttp", "numpy", "openai", "huggingface-hub",
    ]
    inventory = []
    for pkg in packages:
        try:
            v = meta.version(pkg)
            inventory.append({"name": pkg, "version": v})
        except meta.PackageNotFoundError:
            inventory.append({"name": pkg, "version": "not installed"})
    return inventory


if __name__ == "__main__":
    print("=== JFrog AI BOM Demo ===\n")

    print("[1] Component inventory (subset):")
    for comp in build_component_inventory():
        print(f"    {comp['name']}=={comp['version']}")

    print("\n[2] Running HuggingFace summarizer...")
    try:
        summary = run_hf_summarizer(SAMPLE_TEXT)
        print(f"    Summary: {summary}")
    except Exception as exc:
        print(f"    (skipped in CI — no GPU/model cache): {exc}")

    print("\n[3] AI BOM generated via JFrog Xray — see workflow output.")
