# Lab 4 — Локальний запуск і оптимізація моделей

## Files

- `local_models_demo.ipynb` — демо-ноутбук лекції 5, виконаний у Google Colab (T4), з експериментами E1–E6, відповідями на 20 теоретичних питань (0.1) і звітом до секції 1 (1.8)
- `bench_results.csv` — вимірювання `bench.py` до (`before`) і після (`after`) оптимізації
- `app/` — застосунок **commit-helper**: commit message у форматі Conventional Commits за `git diff` через локальну LLM (LM Studio); інструкція — `app/README.md`, тести — `app/tests/`
- `demo/` — демо роботи застосунку
- `tools/` — скрипти з демо-архіву лекції (`bench.py`, `stream_demo.py`, `web/`) і проміжні вимірювання `bench_explore.csv`

## Hardware

Intel Core i5-12500H, 16 GB DDR4-3200, NVIDIA RTX 3050 Laptop 4 GB; модель Qwen3-4B-Instruct-2507 Q4_K_M у LM Studio.
