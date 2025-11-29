# Agent Graph & Architecture

## Overview
The Kasparro Agentic System uses a sequential multi-agent architecture to process marketing queries.

```mermaid
graph TD
    User[User Query] --> Planner
    Planner[Planner Agent] -->|Analysis Plan| Insight
    Data[Data Agent] -->|Data Summary| Insight
    Insight[Insight Agent] -->|Hypotheses| Creative
    Insight -->|Hypotheses| Evaluator
    Creative[Creative Generator] -->|New Concepts| Evaluator
    Evaluator[Evaluator Agent] -->|Final Report| Report[report.md]
```

## Agent Roles

1.  **Planner Agent**:
    *   **Input**: User Query
    *   **Output**: Structured JSON Plan
    *   **Role**: Decomposes the problem into logical analysis steps.

2.  **Data Agent**:
    *   **Input**: CSV Dataset
    *   **Output**: Statistical Summary & Dataframe
    *   **Role**: Loads raw data and provides context (distributions, outliers) to the LLM.

3.  **Insight Agent**:
    *   **Input**: Plan + Data Summary
    *   **Output**: List of Hypotheses (JSON)
    *   **Role**: Correlates data points to find "why" something happened.

4.  **Creative Generator**:
    *   **Input**: Insights
    *   **Output**: Creative Recommendations (JSON)
    *   **Role**: Proposes new ad hooks/copy based on performance gaps.

5.  **Evaluator Agent**:
    *   **Input**: Insights + Creatives
    *   **Output**: Final Markdown Report
    *   **Role**: Quality assurance and synthesis.
