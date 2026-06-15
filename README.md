# JFrog AI BOM Demo

A small ML project — a HuggingFace sentiment classifier — used to demonstrate
**what JFrog can do for AI BOM today** and what's on the roadmap.

## What works today (GA)

| Capability | How |
|---|---|
| Log a custom / HuggingFace model → basic AI BOM in registry | `frogml.huggingface.log_model()` |
| JFrog Curation blocks vulnerable AI/ML packages before install | `jf curation-audit` + curated PyPI remote |

## What's on the roadmap

| Feature | When |
|---|---|
| Standards-based ML-BOM export (CycloneDX 1.7, SPDX 3.0) | Q3 |
| Coverage for HuggingFace Hub, NIM, commercial API models | Q3 |
| Dedicated Governance UI tab | Q3 |
| Cryptographic signing + evidence attachments | Q4 |

## Project layout

```
sentiment_demo.ipynb        ← the ML notebook (start here)
requirements.txt            ← AI/ML deps, some pinned to vulnerable versions
.github/workflows/
  ai-bom-demo.yml           ← CI: Curation gate → notebook execution → model logged
```

## The notebook

`sentiment_demo.ipynb` runs a DistilBERT sentiment classifier on movie reviews and walks through:

1. Loading a HuggingFace pipeline
2. Running inference on sample reviews
3. Visualizing results
4. **Logging the model to JFrog ML via `frogml.huggingface.log_model()`** — this is what creates the AI BOM
5. Showing the basic AI BOM fields captured today
6. Showing the Curation security findings table
7. CI pipeline diagram + Q3/Q4 roadmap

## What the CI workflow demonstrates

| Step | Tool | What the customer sees |
|------|------|----------------------|
| Curation audit | `jf curation-audit` | Which AI packages are blocked before install |
| Curated install | `jf pip install` | 403 on bad packages — never enter the build |
| FrogML SDK install | `pip install frogml-cli` | SDK that generates the AI BOM |
| Notebook execution | `nbconvert` | ML code runs end-to-end; `log_model()` fires |

## Vulnerable packages (intentional — for Curation demo)

| Package | Version | CVE | Severity |
|---------|---------|-----|----------|
| `pyyaml` | 5.4.1 | CVE-2020-14343 | CRITICAL |
| `Pillow` | 9.0.0 | CVE-2022-22815, CVE-2022-22817 | HIGH |
| `aiohttp` | 3.8.1 | CVE-2023-37276, CVE-2023-49081 | HIGH |

## Prerequisites

**JFrog Platform**
- Artifactory curated PyPI remote named `sai-sai-pypi-remote`
- JFrog ML enabled on your instance
- An Artifactory repository for ML models (e.g. `ml-models`)
- A Curation policy blocking CVSS ≥ 7.0

**GitHub repo settings**

| Name | Type | Value |
|------|------|-------|
| `JF_URL` | Variable | `https://<instance>.jfrog.io` |
| `JF_ACCESS_TOKEN` | Secret | Artifactory identity token |

## Run locally

```bash
# Install deps
pip install -r requirements.txt
pip install frogml-cli

# Configure FrogML (one-time)
frogml config add --url=https://<instance>.jfrog.io --access-token=<token>

# Or via env vars
export JF_URL=https://<instance>.jfrog.io
export JF_ACCESS_TOKEN=<token>

# Run the notebook
jupyter notebook sentiment_demo.ipynb
```
