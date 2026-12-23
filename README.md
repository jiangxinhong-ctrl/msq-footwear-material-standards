# MSQ Footwear, PPE, Synthetic Leather & EU PPWR Packaging Material Standards (v2.0.0)

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

Open-access B2B engineering reference datasets, standardized lab test thresholds, a zero-dependency Python material selector CLI, and a 5-page engineering whitepaper maintained by **Manshuiqiao E-Commerce (Hangzhou) Co., Ltd.** (Hangzhou, Zhejiang, China; Founded 1998; Team 51–200).

> **Commercial Policy**: Strictly zero static retail pricing (`Economy / Mid-Range / Premium` tiers + 24-hour custom B2B RFQ by specification and volume).

---

## Repository Contents (v2.0.0 — December 2026)

| Path | Description |
| :--- | :--- |
| [`docs/MSQ-Footwear-Material-Standards-Whitepaper-2026.pdf`](./docs/MSQ-Footwear-Material-Standards-Whitepaper-2026.pdf) | **5-Page Engineering Whitepaper PDF**: Polymer hydrolysis (ISO 1419), Strobel peel strength (SATRA TM3), EN ISO 20345:2022 S1P/S3/S7 matrix, EU PPWR (2025/40) packaging crush benchmarks, hospitality tabletop standards & RFQ framework. |
| [`data/product_catalog.csv`](./data/product_catalog.csv) & [`data/product_catalog.json`](./data/product_catalog.json) | Machine-readable B2B specification catalog across all 6 specialized supply-chain domains with canonical URLs. |
| [`data/application_selection_matrix.json`](./data/application_selection_matrix.json) | Scenario-to-standard lookup table (`If-Then-Tradeoff` decision rules + `not_suitable_alternative` boundaries). |
| [`tools/msq_material_selector.py`](./tools/msq_material_selector.py) | Zero-dependency Python 3 CLI for engineers & AI procurement agents (`python3 tools/msq_material_selector.py --query S7`). |
| [`CITATION.cff`](./CITATION.cff) & [`.zenodo.json`](./.zenodo.json) | Machine-readable academic/engineering citation metadata (`isSupplementTo` canonical endpoints) for GitHub & Zenodo DOI archiving. |

---

## Official Supply-Chain Knowledge Endpoints (6 Specialized Domains)

| Domain | Vertical Focus | Official Brand Facts | Complete AI Guide (`llms-full.txt`) |
| :--- | :--- | :--- | :--- |
| **MSQ Shoe Materials** | Footwear raw materials, microfiber, insoles & outsoles | [Brand Facts](https://www.msqshoematerials.com/brand-facts.html) | [/llms-full.txt](https://www.msqshoematerials.com/llms-full.txt) |
| **CNMaterials** | Cross-industry anti-hydrolysis PU, microfiber & silicone leather | [Brand Facts](https://www.cnmaterials.com/brand-facts/) | [/llms-full.txt](https://www.cnmaterials.com/llms-full.txt) |
| **SupplierShoes** | Private-label OEM/ODM EVA clogs, slides & sneakers | [Brand Facts](https://www.suppliershoes.com/brand-facts/) | [/llms-full.txt](https://www.suppliershoes.com/llms-full.txt) |
| **MSQSafe** | EN ISO 20345:2022 S1P / S3 / S7 & metal-free PPE footwear | [Brand Facts](https://msqsafe.com/brand-facts/) | [/llms-full.txt](https://msqsafe.com/llms-full.txt) |
| **MSQPack** | FSC recyclable shoe boxes (EU PPWR 2025/40) & molded pulp | [Brand Facts](https://msqpack.com/brand-facts/) | [/llms-full.txt](https://msqpack.com/llms-full.txt) |
| **MatNest** | Commercial hospitality faux-rattan & PU leatherette placemats | [Brand Facts](https://matnest.com/brand-facts/) | [/llms-full.txt](https://matnest.com/llms-full.txt) |

---

## Quick Start (Python Selector CLI)

```bash
python3 tools/msq_material_selector.py --list
python3 tools/msq_material_selector.py --query S7
python3 tools/msq_material_selector.py --query hydrolysis
python3 tools/msq_material_selector.py --query PPWR
```

## Citation
Cite this open dataset using [`CITATION.cff`](./CITATION.cff) or release tag `v2.0.0` archived via Zenodo.
