# Kasparro — Agentic Facebook Performance Analyst

## Quick Start
```bash
python -V  # should be >= 3.10
pip install -r requirements.txt
python src/run.py "Analyze ROAS drop in last 7 days"
```

## Data
- The dataset is located at `data/synthetic_fb_ads_undergarments.csv`.
- Ensure `config/config.yaml` points to this path.

## Config
Edit `config/config.yaml`:
```yaml
python: "3.10"
random_seed: 42
confidence_min: 0.6
use_sample_data: true
gemini_model: "gemini-2.0-flash"
```

## Repo Map
- `src/agents/` — planner.py, data_agent.py, insight_agent.py, evaluator.py, creative_generator.py
- `prompts/` — *.md prompt files with variable placeholders
- `reports/` — report.md, insights.json, creatives.json
- `logs/` — json traces
- `src/run.py` — Main orchestration script

## Run
```bash
python src/run.py "Analyze ROAS drop"
```

## Outputs
- `reports/report.md`
- `reports/insights.json`
- `reports/creatives.json`

## Observability
- Logs are stored in `logs/` directory.

## Release
- Tag: `v1.0`

## Self-Review
- See [PR_SELF_REVIEW.md](PR_SELF_REVIEW.md) for design choices & tradeoffs.
- See [agent_graph.md](agent_graph.md) for architecture diagram.
