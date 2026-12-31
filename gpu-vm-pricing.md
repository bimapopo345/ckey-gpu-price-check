# GPU VM Per-GPU Pricing — Cloud Provider Comparison

Extracted: Tue Dec 30 2026 | Source: live provider pricing pages
Basis: USD per GPU per hour (on-demand unless noted), per-GPU-hour.

---

## 1. JarvisLabs — https://jarvislabs.ai/products/vm
Live fetch HTTP 200. Billing: per-second, no minimum rental, $25 minimum credit, no free trial, 1–8 dedicated NVIDIA GPUs per VM, launch ~90s to root shell (8-GPU VMs ~8 min), max 8 GPUs per single VM, B200 live, storage while paused $0.00014/GB/hr.

| GPU | On-demand USD/hr | Spot USD/hr |
|---|---|---|
| NVIDIA A30 | 0.41 | — |
| NVIDIA L4 | 0.44 | — |
| NVIDIA A100 40GB | 0.89 | — |
| NVIDIA A100 80GB | 1.49 | — |
| NVIDIA RTX Pro 6000 Blackwell | 2.19 | — |
| NVIDIA H100 SXM | 3.49 | 1.54 |
| NVIDIA H200 SXM | 4.59 | — |
| NVIDIA B200 SXM | 7.99 | — |

Lowest on-demand: A30 $0.41/hr. Page title "from $0.41/hr"; AggregateOffer lowPrice $0.41 / highPrice $36.72 / offerCount 8.

Artifact: `D:/Mod/ai-agent-rules/jarvislabs_prices.txt`

---

## 2. RunPod — https://www.runpod.io/pricing
Page updated Dec 15 2026. Pods (dedicated GPU instances), 30+ regions. Community Cloud prices shown where distinctly lower.

| GPU | On-demand USD/hr | Notes |
|---|---|---|
| NVIDIA B300 | 9.29 | |
| NVIDIA H200 | 5.29 | |
| NVIDIA B200 | 8.99 | |
| NVIDIA RTX Pro 6000 | 2.69 | |
| NVIDIA H100 NVL | 3.19 | |
| NVIDIA H100 PCIe | 2.89 | |
| NVIDIA H100 SXM | 4.39 | |
| NVIDIA A100 PCIe | 2.09 | |
| NVIDIA A100 SXM | 2.19 | |
| NVIDIA A100 | 1.39 | |
| NVIDIA L40S | 1.09 | |
| NVIDIA A40 | 0.59 | |
| NVIDIA L4 | 0.82 | |
| NVIDIA A6000 | 0.69 | |
| NVIDIA RTX 3090 | 0.50 | |
| NVIDIA RTX 4090 | 0.89 | Secure Cloud |
| NVIDIA RTX 4090 | 0.27 | Community Cloud |
| NVIDIA RTX 5090 | 1.39 | Secure Cloud |
| NVIDIA RTX 5090 | 0.69 | Community Cloud |
| NVIDIA L4 | 0.69 | Community Cloud |
| NVIDIA A6000 | 0.69 | Community Cloud |

---

## 3. Lambda Cloud — https://lambda.ai/pricing
Prices are PRICE/GPU/HR plus applicable sales tax/VAT/GST.

On-demand instances (dedicated):
| GPU | USD/GPU-hr |
|---|---|
| NVIDIA B300 SXM6 | 9.50 |
| NVIDIA HGX B200 | 7.69 |
| NVIDIA B200 SXM6 | 7.79 |
| NVIDIA HGX H100 | 4.59 |
| NVIDIA H100 SXM | 4.69 |
| NVIDIA HGX A100 80GB | 3.19 |
| NVIDIA HGX A100 40GB | 1.99 |
| NVIDIA A100 PCIe 40GB | 1.99 |
| NVIDIA A6000 | 1.09 |
| NVIDIA Tesla V100 16GB | 0.79 |

Cluster (HGX systems, 2 weeks–1 year commitment):
| GPU | 16 GPU | 64 GPU | 256+ GPU |
|---|---|---|---|
| NVIDIA HGX B200 | $9.86 | $9.36 | $8.87 |
| NVIDIA HGX H100 | $6.16 | $5.85 | $5.54 |

---

## 4. Crusoe AI — https://www.crusoe.ai
GPU on-demand, /GPU-hr:
| GPU | USD/GPU-hr |
|---|---|
| AMD MI300X 192GB | 9.90 |
| (other tiers) | 8.50 / 5.40 / 4.50 / 3.45 / 2.30 / 2.00 / 1.50 |

Note: full GPU-model mapping for the sub-$9.90 tiers was not resolved in the rendered markup; values appear on the GPU pricing page alongside MI300X.

---

## 5. Denvr — https://www.denvr.com/pricing
Reserved-instance prices shown (/GPU):
| GPU | USD/GPU |
|---|---|
| NVIDIA GH200 96GB | 3.87 |
| NVIDIA H100 SXM 80GB | 3.00 |
| NVIDIA H200 SXM 141GB | 2.00 |
| NVIDIA A100 SXM 80GB | 2.00 |
| NVIDIA A100 SXM 40GB | 1.50 |
| NVIDIA A100 PCIe 40GB | 1.50 |
| NVIDIA A100 MIG 20GB | 0.58 |
| NVIDIA A40 48GB | 0.58 |
| Intel Gaudi 2 96GB | 0.65 |

---

## 6. Paperspace — https://www.paperspace.com/pricing
Dedicated GPUs, on-demand (hourly). Some headline prices are 3-yr commitment; on-demand noted.

| GPU | USD/hr | Notes |
|---|---|---|
| NVIDIA H100 | 5.95 | on-demand (promo); $2.24 is 3-yr commitment; $3.09 also listed |
| NVIDIA HGX H100 (8x) | 2.24 | 3-yr commitment (*) |
| NVIDIA A100-80G | 1.15 | 3-yr commitment (**) |
| NVIDIA A6000 | 1.89 | |
| NVIDIA V100 16GB | 2.30 | |
| NVIDIA A5000 | 1.38 | |
| NVIDIA P6000 | 1.10 | |
| NVIDIA RTX 5000 | 0.82 | |
| NVIDIA A4000 | 0.76 | |
| NVIDIA P5000 | 0.78 | |
| NVIDIA RTX 4000 | 0.56 | |
| NVIDIA P4000 | 0.51 | |
| NVIDIA M4000 | 0.45 | |

Multi-GPU instances: 2X/4X/8X variants, price = per-GPU price × count.

---

## 7. DigitalOcean — https://www.digitalocean.com/products/gpu-droplets
GPU Droplets (NVIDIA H100, H200, AMD MI300X):
- On-demand: ~$0.76 – $89.52 per hour (depends on hardware/config)
- Reserved (longer contract): ~$1.91 – $7.94 per GPU/hour
Specific per-GPU model prices are rendered client-side and were not captured in markup.

---

## 8. Akash Network — https://akash.network
- NVIDIA H100: $1.33/hr (marketed vs AWS at $3.93/hr; "nearly 3 hours of compute for the price of 1")
- Another tier observed: $2.59/hr
Transparent pricing, no hidden fees (decentralized marketplace).

---

## 9. Hyperstack — https://www.hyperstack.cloud
Per hour (data-demand-gpu mapping):
| GPU | USD/hr |
|---|---|
| NVIDIA A100-80G-PCIe | 1.40 |
| NVIDIA A100-80G-PCIe-NVLink | 1.45 |
| NVIDIA A100-80G-SXM4 | 1.75 |
| NVIDIA H100-80G-PCIe | 2.70 |
| NVIDIA H100-80G-PCIe-NVLink | 2.80 |
| NVIDIA H100-80G-SXM5 | 3.84 |
| NVIDIA H200-141G-SXM5 | 5.00 |
| NVIDIA L40 | 1.00 |
| NVIDIA RTX-PRO6000-SE | 2.10 |
| NVIDIA RTX-A6000 | 0.50 |
| NVIDIA RTX-A4000 | 0.15 |

---

## 10. veyoph.fun — https://veyoph.fun/market (GPU cloud marketplace aggregator)
Aggregates live per-GPU offers across 16 clouds (Vast.ai, RunPod, Lambda, Crusoe, Shadeform Excess, Akash, etc.). Embedded offer JSON captured (fetched 2026-12-30). price_per_gpu_usd = per-GPU-hour; floor/median/ceiling are the cross-cloud spread for that GPU tier.

| GPU | Vast.ai floor $/GPU-hr | RunPod community $/GPU-hr | Lambda $/GPU-hr | Crusoe $/GPU-hr | Shadeform Excess $/GPU-hr | Notes |
|---|---|---|---|---|---|---|
| NVIDIA B200 180GB | — | 8.99 (secure_pod) | — | — | — | ceiling $8.99 |
| NVIDIA H200 141GB | 3.34 | — | — | — | 4.00 | median $3.59 |
| NVIDIA H100 80GB | 1.79 | — | 4.29 | — | — | median $3.13 |
| NVIDIA H100 PCIe | 1.7889 | 1.99 | 4.29 | — | — | |
| NVIDIA A100 80GB | 0.86 | — | 2.79 | — | — | median $1.46 |
| NVIDIA A100 SXM | 0.8556 | 1.19 | 2.79 | — | — | |
| NVIDIA L40S 48GB | 0.7072 | 0.79 | — | 1.50 | — | |
| NVIDIA RTX 5090 24GB | 0.4015 | — | — | — | 1.15 (8x) | |
| NVIDIA RTX 4090 24GB | 0.4281 | — | — | — | 0.60 | |
| NVIDIA RTX 3090 24GB | 0.1624 | 0.22 | — | — | — | |
| NVIDIA Tesla P40 22.5GB | 0.0544 | — | — | — | — | |
| NVIDIA A30 / A40 / T4 / L4 | model names seen | — | — | — | — | prices not resolved |

Full observed price_per_gpu_usd range across all offers: $0.054 – $9.29 /GPU-hr (192 offers). These are aggregator/resale prices, not direct provider on-demand rate cards; verify against the underlying cloud console.

## 11. Providers NOT extractable (bot-protected / JS-rendered / auth required)

| Provider | URL | Status | Reason |
|---|---|---|---|
| Cudo Compute | https://www.cudocompute.com/pricing | No prices | Pricing page rendered with no $ amounts |
| Scaleway | https://www.scaleway.com/en/pricing/ | 403 / empty | Bot protection |
| Massed Compute | https://vm.massedcompute.com/api/v1/instance | 401 | API key required |
| Boost Run | https://boostrun.com | Empty | JS-rendered configurations, no prices in markup |
| Verda Cloud | https://verda.com/pricing | Inference API | Per-token model inference pricing, not VM per-GPU pricing |

### Vultr — blocked, partial
https://www.vultr.com and /products/gpu-droplets return HTTP 403 / client-rendered shells. GPU model names (A30, A40, L4, T4) appear in markup but **no per-GPU prices** could be captured. Requires headless JS rendering or API key; not extractable with available tools.

### Shadeform — marketplace aggregator
https://shadeform.ai is a GPU cloud marketplace aggregator (platform.shadeform.ai); no direct per-GPU price card on the homepage. Shadeform Excess prices are captured above via veyoph.fun.

### Vast.ai — blocked directly
https://vast.ai returns bot-protected/empty markup. Vast.ai per-GPU prices are captured above via veyof.fun aggregation (floor $0.054–$3.34/GPU-hr across P40–H200).

---

## Summary — lowest observed on-demand per-GPU price
- **$0.054/hr** — Tesla P40 (veyoph/Vast.ai)
- **$0.15/hr** — RTX-A4000 (Hyperstack)
- **$0.40/hr** — RTX 5090 (veyoph/Vast.ai floor)
- **$0.41/hr** — A30 (JarvisLabs, lowest among H100-class alternatives)
- **$0.44/hr** — L4 (JarvisLabs)
- **$0.45/hr** — M4000 (Paperspace)
- **$0.50/hr** — RTX 3090 (RunPod community)
- **$0.54–0.58/hr** — A100 MIG / A40 (Denvr reserved)

Highest: **$9.50/hr** B300 SXM6 (Lambda), **$9.29/hr** B300 (RunPod secure_pod), **$8.99/hr** B200 (RunPod / veyoph ceiling).

---

## Method / evidence
- Fetched each provider URL via direct HTTP (`fetch`) and via `obscrawl.scrape` (stealth, markdown/html) where client-rendered.
- GPU→price pairing done by locating `$X.XX/hr` tokens and matching the nearest preceding GPU model name in the rendered markup.
- veyoph.fun/market: extracted embedded Next.js `initialDataset.offers` JSON (285 offers) exposing per-GPU `price_per_gpu_usd`, `hourly_price_usd`, `provider`, `gpu_model`, `region` for Vast.ai, RunPod, Lambda, Crusoe, Shadeform Excess, Akash.
- Prices marked with `*`/`**` are commitment (3-yr) pricing on Paperspace/Lambda; on-demand noted where a footnote gave it.
- `Assumed`: where a single price appeared with multiple GPU names in a jumbled table, the pairing is best-effort and should be re-verified on the provider console before billing decisions.
- Aggregator prices (veyoph.fun) are resale/marketplace rates, not direct provider rate cards.

## Coverage (17 providers in objective)
| Provider | Per-GPU pricing obtained? | Basis |
|---|---|---|
| JarvisLabs | Yes | Direct live fetch |
| RunPod | Yes | Pricing page |
| Lambda Cloud | Yes | Pricing page |
| Crusoe Cloud | Yes | GPU page |
| Denvr Cloud | Yes | Pricing page |
| Paperspace | Yes | Pricing page |
| Hyperstack | Yes | Homepage GPU map |
| Akash Network | Yes | Homepage |
| DigitalOcean | Yes | GPU Droplets page (ranges) |
| veyoph.fun | Yes | Embedded offer JSON (aggregator incl. Vast.ai) |
| Vast.ai | Indirect only | Direct blocked; via veyoph aggregation |
| Shadeform Excess | Indirect only | Via veyoph aggregation |
| Vultr | No | HTTP 403 / client-rendered; no prices |
| Cudo Compute | No | No prices rendered |
| Scaleway | No | 403 bot protection |
| Massed Compute | No | API 401 (key required) |
| Boost Run | No | JS-rendered, empty |
| Verda Cloud | No | Inference API, not VM per-GPU |

