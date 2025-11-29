# PR Self-Review

## Design Choices

### 1. Modular Agent Architecture
I chose to separate each agent into its own class (`src/agents/*.py`). This adheres to the **Single Responsibility Principle**.
*   **Tradeoff**: More files to manage.
*   **Benefit**: Easier to test, debug, and swap out individual agent logic.

### 2. Externalized Prompts
Prompts are stored in `prompts/*.md` rather than hardcoded in Python strings.
*   **Tradeoff**: Requires file I/O to load.
*   **Benefit**: Prompts can be iterated on by non-engineers without touching code.

### 3. Config-Driven
All thresholds and paths are in `config/config.yaml`.
*   **Benefit**: Easy to switch datasets or models without code changes.

### 4. CLI Interface
The system is run via `python src/run.py "Query"`.
*   **Benefit**: Standard interface for automation and testing.

## Limitations
*   **Memory**: The system currently does not have long-term memory (vector DB) as it was an optional requirement and I focused on robustness of the core loop.
*   **Data Loading**: It loads the entire CSV into Pandas. For massive datasets, a SQL-based agent would be better.
