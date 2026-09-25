<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile-hero-dark.svg">
  <img alt="Bhushan Kinge — AI systems builder. A visual pipeline turns unstructured text into typed, measured decisions." src="assets/profile-hero-light.svg" width="100%">
</picture>

<div align="center">
  <strong>AI systems · model evaluation · efficient inference</strong>
  <br>
  <sub>Computer Science at the University of Southern California · Los Angeles</sub>
</div>

## I build decision systems for messy, real-world data.

I work where machine learning meets systems engineering: smaller models, structured outputs, reproducible evaluations, and the infrastructure required to make all of that useful. I care about the measurements after accuracy too—calibration, latency, throughput, and cost.

Right now, I am exploring how non-autoregressive models can make fast, typed decisions over text, and how those systems compare with much larger language models on real workloads.

## Selected work

| Project | What I am investigating |
|---|---|
| **[Laya](https://github.com/bhushankinge/laya)** | A 421M-parameter, non-autoregressive decision engine for typed choice, score, and yes/no questions over text in 100+ languages. |
| **[Jev · Laya · Qwen classification study](https://github.com/bhushankinge/jev-laya-classification-bench)** | A reproducible comparison on 12,000 U.S. federal IT solicitations, evaluated against what a reseller actually quoted. |
| **[Laya CUDA benchmark](https://github.com/bhushankinge/laya-cuda-bench)** | Throughput, p99 latency, and cost across laptop, workstation, datacenter, and MIG GPUs—with optimized runtimes and LLM/API baselines. |
| **[GLiNER2](https://github.com/bhushankinge/GLiNER2)** | Unified, schema-driven information extraction from unstructured text. |

## How I approach the work

```text
research question → reproducible run → honest metric → engineering decision
```

- Evaluate on operational data, not just convenient datasets.
- Measure confidence and calibration, not only top-line accuracy.
- Treat latency, throughput, and cost as model-quality dimensions.
- Publish the method, limitations, and artifacts needed to reproduce a result.

## Working with

`Python` · `PyTorch` · `CUDA` · `Transformers` · `vLLM` · `TensorRT` · `ONNX Runtime` · `FastAPI` · `Docker` · `PostgreSQL`

---

<div align="center">
  <sub>Interested in efficient AI systems, evaluation, or information extraction? Explore the projects above or <a href="https://github.com/bhushankinge?tab=repositories">browse my repositories</a>.</sub>
</div>
