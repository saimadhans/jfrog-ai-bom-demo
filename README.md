# JFrog AI BOM Demo

Demonstrates how JFrog generates an **AI Bill of Materials (AI BOM)** for machine learning / LLM projects — combining Curation supply-chain gating with Xray's CycloneDX SBOM enriched with ML-specific metadata.

## What this demo shows

| Step | What happens | JFrog capability |
|------|-------------|-----------------|
| 1 | Curation audit flags vulnerable AI packages **before** install | JFrog Curation |
| 2 | `pip install` routes through a curated PyPI remote — blocked packages get 403 | Artifactory curated remote |
| 3 | `jf audit` produces a CycloneDX BOM of the full AI/ML dependency graph + CVEs | Xray SBOM / AI BOM |
| 4 | `jf sbom-enrich` layers EPSS, contextual analysis, known-exploit flags onto the BOM | Xray enrichment |
| 5 | AI BOM uploaded as a build artifact for compliance review | GitHub Actions artifact |

## Vulnerable packages (intentional)

These are pinned to old versions to trigger Curation policies and populate the AI BOM with real findings:

| Package | Version | Notable CVEs |
|---------|---------|-------------|
| `langchain` | 0.0.150 | Arbitrary code execution via prompt injection |
| `Pillow` | 9.0.0 | CVE-2022-22815, CVE-2022-22817 (buffer overflow) |
| `aiohttp` | 3.8.1 | CVE-2023-37276, CVE-2023-49081 |
| `pyyaml` | 5.4.1 | CVE-2020-14343 (arbitrary code execution) |

## Prerequisites

### JFrog Platform
- Artifactory with a **curated PyPI remote** named `sai-sai-pypi-remote`
- Xray with the **SBOM Service** enabled and the PyPI repo indexed
- A Curation policy on the remote (e.g. block CVSS ≥ 7.0)

### GitHub repo secrets / variables

| Name | Type | Value |
|------|------|-------|
| `JF_URL` | Variable | `https://<your-instance>.jfrog.io` |
| `JF_ACCESS_TOKEN` | Secret | Artifactory identity token |

## Running locally

```bash
# Audit against JFrog (requires jf CLI configured)
jf audit --requirement-file=requirements.txt --format=cyclonedx | tee ai-bom.cdx.json

# Enrich the BOM
jf sbom-enrich --sbom ai-bom.cdx.json --output ai-bom-enriched.cdx.json

# Curation pre-check
jf curation-audit --requirement-file=requirements.txt --format=table
```

## AI BOM vs traditional SBOM

A traditional SBOM covers software library dependencies. An **AI BOM** extends this with:

- **ML model provenance** — model ID, architecture, framework (via JFrog Catalog `mlModelMetadata`)
- **Training data references** — dataset lineage tracked through Artifactory
- **AI-specific CVEs** — vulnerabilities in inference frameworks (PyTorch, transformers)
- **Operational risk** — end-of-life ML libraries, low-activity maintainers

JFrog surfaces all of this through Xray + the OneModel GraphQL API.
