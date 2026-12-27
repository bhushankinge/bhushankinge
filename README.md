<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img alt="Bhushan Kinge. AI engineer working on inference and ML systems. I build AI systems end to end: serving, retrieval, evaluation, and the software around them." src="assets/hero-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://www.linkedin.com/in/bhushankinge"><b>LinkedIn</b></a>
  &nbsp;·&nbsp;
  <a href="https://github.com/bhushankinge/laya-cuda-bench/blob/main/REPORT.md"><b>Latest study</b></a>
  &nbsp;·&nbsp;
  <a href="https://github.com/bhushankinge?tab=repositories"><b>All repositories</b></a>
</p>

## What I do

I am an AI engineer. Day to day I ship the whole system: the model server, the retrieval and evaluation around it, and the backend and product code that make it useful. The part I am going deepest on is **inference**: how many requests one GPU can really serve, where tail latency breaks, and what each answer costs.

<table>
  <tr>
    <td width="33%" valign="top">
      <b>⚡ Inference and serving</b><br><br>
      LLM serving on on-prem H100s with vLLM, plus my own research on capacity under p99 latency budgets, runtimes and GPU sizing.
    </td>
    <td width="33%" valign="top">
      <b>🔎 Applied AI</b><br><br>
      Hybrid-retrieval RAG, document pipelines, structured output, and eval gates that every prompt or retrieval change has to pass.
    </td>
    <td width="33%" valign="top">
      <b>🛠️ Software engineering</b><br><br>
      Backends and APIs, full-stack web apps, data pipelines, CI and releases. I have led a team through a production rebuild.
    </td>
  </tr>
</table>

## Toolbox

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/toolbox-dark.svg">
  <img alt="Skills. Inference and GPUs: vLLM, PyTorch, TensorRT, CUDA, ONNX Runtime, KServe, FP8 serving, KV and prefix caching, MIG, Transformers. Retrieval and evals: RAG, hybrid search, reranking, pgvector, structured output, golden sets, LLM-as-judge, eval gates. Languages and frameworks: Python, TypeScript, JavaScript, Go, SQL, FastAPI, Celery, React, Node.js, Express, Flask. ML and data: XGBoost, scikit-learn, TensorFlow, Keras, NumPy, pandas, Jupyter. Infrastructure: Linux, Docker, Kubernetes, GitHub Actions, PostgreSQL, Redis, MongoDB, MinIO, nginx, Proxmox, AWS, Bash." src="assets/toolbox-light.svg" width="100%">
</picture>

## Inference research: measured, not estimated

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/numbers-dark.svg">
  <img alt="175 decisions per second on one H100 with p99 under 130 ms. $0.66 per million decisions self-hosted. 10 million decisions a day replayed on a single card with zero errors. 74 of 74 parity runs match the FP32 reference." src="assets/numbers-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/knee-dark.svg">
  <img alt="p99 latency against achieved decisions per second. The largest load that holds p99 under 130 ms is 42 decisions/s on an RTX PRO 5000 laptop, 93 on an H100 with eager FP16 and 175 on the same H100 with TensorRT. A 35B LLM on vLLM reaches 200 decisions/s at a p99 of about 1.06 seconds." src="assets/knee-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/backends-dark.svg">
  <img alt="Static throughput relative to eager FP16 on three GPUs. torch.compile FP16 is 1.41 to 1.58 times faster, TensorRT FP16 1.19 to 1.35 times, ONNX Runtime CUDA 0.71 to 0.79 times, eager FP32 0.24 to 0.48 times." src="assets/backends-light.svg" width="100%">
</picture>

<sub>All numbers come from the committed results of my <a href="https://github.com/bhushankinge/laya-cuda-bench">GPU inference capacity study</a>: four NVIDIA GPUs, five backends, MIG slicing, a hosted API and two LLM baselines. The <a href="https://github.com/bhushankinge/laya-cuda-bench/blob/main/REPORT.md">full report</a> traces every table to the file behind it.</sub>

## Engineering work

| Role | What I built |
|---|---|
| **AI Engineer**<br><sub>2025 – now</sub> | Production LLM serving on on-prem H100 and RTX PRO 6000 GPUs with vLLM (FP8, prefix caching, health watchdog). A hybrid-retrieval RAG backend on pgvector and Postgres full-text search, where golden-set tuning and a reranker took evidence recall from 0.51 to 0.93. A versioned document pipeline (extract, chunk, embed, label) and the eval gates around it. Led the team rebuilding the company CRM: 250+ pull requests, code review and production releases. |
| **Machine Learning Intern**<br><sub>2024 – 2025</sub> | A document ingestion pipeline for receipts and invoices that cut a client assessment from about two months to about one week. An XGBoost classifier trained and served on AWS SageMaker, and an internal chat over the supply-chain database on ECS, SQS and RDS. |
| **Technical Support Engineer**<br><sub>2022 – 2023</sub> | Production incidents for enterprise backup customers across Linux, Solaris, AIX and Windows Server. |

<sub>M.S. Computer Science, University of Southern California (2025) · B.E. Information Technology, Savitribai Phule Pune University (2022)</sub>

## Open source and projects

**Merged upstream**

- [fastino-ai/GLiNER2 #173](https://github.com/fastino-ai/GLiNER2/pull/173): apply the classification calibrator at decode time · [#174](https://github.com/fastino-ai/GLiNER2/pull/174): model list docs
- [NandhaKishorM/laya #436](https://github.com/NandhaKishorM/laya/pull/436): let a GPU image run inference without a C compiler · [#451](https://github.com/NandhaKishorM/laya/pull/451): autocast dtype override · [#429](https://github.com/NandhaKishorM/laya/pull/429): independent NVIDIA capacity results

**My repositories**

| Project | What it is | Built with |
|---|---|---|
| **[GPU inference capacity under a p99 SLO](https://github.com/bhushankinge/laya-cuda-bench)** | How many decisions per second one NVIDIA GPU can serve inside a latency budget, and what a million costs. Laptop to H100, whole card vs MIG slices. | PyTorch · TensorRT · ONNX Runtime · vLLM · Kubernetes |
| **[Small typed models vs a 35B LLM](https://github.com/bhushankinge/jev-laya-classification-bench)** | 12,000 real solicitations graded against what was actually quoted: accuracy, calibration, auto-accept cutoffs and cost. | Python · PostgreSQL · pytest · GitHub Actions |
| **[Stock trading web app](https://github.com/bhushankinge/MERN_Stock_Excahange)** · **[Flask version](https://github.com/bhushankinge/Flask-Stock_Exchange)** | Full-stack search, charts, watchlist and a buy/sell portfolio. | React · Node.js · Express · MongoDB · Flask |
| **Job-posting notifier** (private) | A Go service that polls 40+ company career sites and Workday boards, removes duplicates and stores new postings. | Go |
| **[Resume parser and analyzer](https://github.com/bhushankinge/Resume_parser_and_analyzer)** | CNN and LSTM line classifiers that turn PDF and DOCX resumes into structured fields. | Keras · TensorFlow · NLTK |
| **[POS tagging with HMM + Viterbi](https://github.com/bhushankinge/HMM-Viterbi-POS-Tagging)** · **[NER tagging](https://github.com/bhushankinge/NER-Tagging)** | Sequence labeling built from first principles. | Python · Jupyter |

## Questions I am chasing next

- **Compiled serving.** `torch.compile` wins every static benchmark I ran but recompiles per batch shape. What does it take to serve with it?
- **Length-aware capacity.** Long inputs cost 3 to 5 times a short one and set the low-load p99. Capacity should be reported per length bucket.
- **The LLM decode ceiling.** With guided JSON, a 4B and a 35B model both top out near 200 decisions/s per card. The workload is bound by decode steps, not weights. How far can that move?

## Contribution activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/bhushankinge/bhushankinge/output/snake-dark.svg">
  <img alt="Animation of a snake eating the squares of my GitHub contribution calendar" src="https://raw.githubusercontent.com/bhushankinge/bhushankinge/output/snake-light.svg" width="100%">
</picture>

<p align="center">
  <sub>Working on inference, evaluation or model serving? I am always up for comparing notes: <a href="https://www.linkedin.com/in/bhushankinge">find me on LinkedIn</a>.</sub>
</p>
