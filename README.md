# JFrog AI BOM Demo

Demonstrates two things JFrog does for AI/ML projects **today**:

1. **AI BOM** — a data scientist fine-tunes a model and logs it to JFrog ML via the FrogML SDK. That single call automatically creates the basic AI BOM in the registry.
2. **Curation** — JFrog blocks vulnerable AI/ML packages before they reach the build.

These are two separate flows. The notebook is the data scientist story. GitHub Actions is the security gate story.

---

## Story 1 — AI BOM (data scientist workflow)

**Run the notebook locally:**

```bash
pip install -r requirements.txt
pip install frogml-cli

# Configure FrogML (one-time)
frogml config add --url=https://<instance>.jfrog.io --access-token=<token>
# or via env vars:
export JF_URL=https://<instance>.jfrog.io
export JF_ACCESS_TOKEN=<token>

jupyter notebook sentiment_demo.ipynb
```

The notebook walks through:

| Section | What it shows |
|---|---|
| 1 · Setup | Imports including FrogML SDK |
| 2 · Model Metadata | Base DistilBERT loaded — AIBOM Component 1 |
| 3 · Dataset Metadata | Custom labeled dataset + SHA-256 hash — AIBOM Component 2 |
| 4 · Fine-Tune | 1-epoch training loop on in-house data — AIBOM Component 3 |
| 5 · Inference | Run the custom model on new reviews |
| 6 · Log to JFrog ML | `frogml.huggingface.log_model()` → **AI BOM created here** |
| 7 · Basic AI BOM | All four AIBOM components shown (model · dataset · pipeline · relationships) |
| 8 · Curation | Security findings on the vulnerable packages |
| 9 · Roadmap | Q3: CycloneDX 1.7 / SPDX 3.0 · Q4: signing + evidence |

**What gets created in JFrog ML after `log_model()`:**

```
Model registry entry
├── Component 1: Model metadata (name, version, architecture, parameters, task)
├── Component 2: Dataset metadata (name, source, record count, SHA-256 hash)
├── Component 3: Training pipeline (optimizer, lr, epochs, loss, accuracy)
└── Component 4: Relationship (model@v1.0 ← trained_on → dataset@1.0.0)
```

---

## Story 2 — Curation gate (CI workflow)

The GitHub Actions workflow shows JFrog blocking vulnerable AI/ML packages in CI.
Training does not happen in CI — this workflow is purely the security gate.

```
push → jf curation-audit → report blocked packages
     → jf pip install (curated remote) → 403 on blocked packages
```

**Vulnerable packages (intentional):**

| Package | Version | CVE | Severity |
|---|---|---|---|
| `pyyaml` | 5.4.1 | CVE-2020-14343 | CRITICAL |
| `Pillow` | 9.0.0 | CVE-2022-22815, CVE-2022-22817 | HIGH |
| `aiohttp` | 3.8.1 | CVE-2023-37276, CVE-2023-49081 | HIGH |

**GitHub repo settings needed to run the workflow:**

| Name | Type | Value |
|---|---|---|
| `JF_URL` | Variable | `https://<instance>.jfrog.io` |
| `JF_ACCESS_TOKEN` | Secret | Artifactory identity token |

---

## Roadmap

| Feature | When |
|---|---|
| Standards-based ML-BOM: CycloneDX 1.7 + SPDX 3.0 | Q3 |
| Coverage for HuggingFace Hub, NIM, OpenAI, Gemini | Q3 |
| 13-field ML-BOM + Governance UI tab | Q3 |
| Cryptographic signing + evidence attachments | Q4 |
