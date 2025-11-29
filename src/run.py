import argparse
import json
import os
import sys

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.utils import load_config, LLMClient, logger
from src.agents.planner import PlannerAgent
from src.agents.data_agent import DataAgent
from src.agents.insight_agent import InsightAgent
from src.agents.evaluator import EvaluatorAgent
from src.agents.creative_generator import CreativeGeneratorAgent

def main():
    parser = argparse.ArgumentParser(description="Kasparro Agentic FB Analyst")
    parser.add_argument("query", type=str, help="Analysis query (e.g., 'Analyze ROAS drop')")
    args = parser.parse_args()

    # Load Config & Init LLM
    config = load_config()
    llm = LLMClient(config)
    
    # Ensure reports directory exists
    if not os.path.exists('reports'):
        os.makedirs('reports')

    # 1. Planner Agent
    planner = PlannerAgent(llm)
    plan = planner.create_plan(args.query)

    # 2. Data Agent
    data_agent = DataAgent(llm, config['data_path'])
    df, data_summary = data_agent.load_and_summarize()
    if df is None:
        logger.error("Pipeline aborted due to data loading error.")
        return

    # 3. Insight Agent
    insight_agent = InsightAgent(llm)
    insights = insight_agent.generate_insights(args.query, data_summary, plan, df)
    
    with open('reports/insights.json', 'w') as f:
        json.dump(insights, f, indent=2)
    logger.info("Saved reports/insights.json")

    # 4. Creative Generator Agent
    creative_agent = CreativeGeneratorAgent(llm)
    creatives = creative_agent.generate(insights, df)
    
    with open('reports/creatives.json', 'w') as f:
        json.dump(creatives, f, indent=2)
    logger.info("Saved reports/creatives.json")

    # 5. Evaluator Agent
    evaluator = EvaluatorAgent(llm)
    report = evaluator.evaluate(insights, creatives)
    
    with open('reports/report.md', 'w') as f:
        f.write(report)
    logger.info("Saved reports/report.md")

    print("\n✅ Analysis Complete. Check the 'reports/' directory.")

if __name__ == "__main__":
    main()
