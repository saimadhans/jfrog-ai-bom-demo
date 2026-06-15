# JFrog AI BOM Demo

A small ML project — a HuggingFace sentiment classifier — used to demonstrate
how JFrog generates an **AI Bill of Materials (AI BOM)** for machine learning projects.

## Project layout

```
sentiment_demo.ipynb        ← the ML notebook (start here)
requirements.txt            ← AI/ML deps, some pinned to vulnerable versions
.github/workflows/
  ai-bom-demo.yml           ← CI: Curation gate → AI BOM generation → upload
```

## The notebook

`sentiment_demo.ipynb` runs a DistilBERT sentiment classifier on movie reviews.
It walks through:

1. Loading a HuggingFace pipeline
2. Running inference on sample reviews
3. Visualizing results with matplotlib
4. Printing the component inventory — the direct input to the AI BOM
5. Showing a simulated Xray findings table for the vulnerable packages

## What the CI workflow demonstrates

| Step | Tool | What the customer sees |
|------|------|----------------------|
| Curation audit | `jf curation-audit` | Which AI packages are blocked before install |
| Curated install | `jf pip install` | 403 on bad packages — never enter the build |
| Notebook execution | `nbconvert` | Proof the ML code runs end-to-end |
| AI BOM generation | `jf audit --format=cyclonedx` | Full dep graph + CVEs = AI BOM |
| BOM enrichment | `jf sbom-enrich` | Contextual analysis + EPSS layered on |
| Artifact upload | GitHub Actions | AI BOM stored for compliance review |

## Vulnerable packages (intentional)

| Package | Version | CVE | Severity |
|---------|---------|-----|----------|
| `Pillow` | 9.0.0 | CVE-2022-22815, CVE-2022-22817 | HIGH |
| `aiohttp` | 3.8.1 | CVE-2023-37276, CVE-2023-49081 | HIGH |
| `pyyaml` | 5.4.1 | CVE-2020-14343 | CRITICAL |

## Prerequisites

**JFrog Platform**
- Artifactory curated PyPI remote named `sai-sai-pypi-remote`
- Xray with SBOM Service enabled and the PyPI remote indexed
- A Curation policy blocking CVSS ≥ 7.0

**GitHub repo settings**

| Name | Type | Value |
|------|------|-------|
| `JF_URL` | Variable | `https://<instance>.jfrog.io` |
| `JF_ACCESS_TOKEN` | Secret | Artifactory identity token |

## Run locally

```bash
pip install -r requirements.txt
jupyter notebook sentiment_demo.ipynb

# Generate AI BOM (requires jf CLI)
jf audit --requirement-file=requirements.txt --format=cyclonedx | tee ai-bom.cdx.json
jf sbom-enrich --sbom ai-bom.cdx.json --output ai-bom-enriched.cdx.json
```
