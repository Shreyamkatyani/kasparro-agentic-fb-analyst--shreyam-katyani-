import json
from src.utils import logger, load_prompt

class PlannerAgent:
    def __init__(self, llm):
        self.llm = llm
        self.prompt_template = load_prompt("planner")

    def create_plan(self, user_query):
        logger.info("Planner Agent: Creating plan...")
        prompt = self.prompt_template.format(user_query=user_query)
        response = self.llm.generate(prompt)
        try:
            plan = json.loads(response)
            logger.info(f"Plan created with {len(plan.get('plan_steps', []))} steps.")
            return plan
        except json.JSONDecodeError:
            logger.error("Planner Agent: Failed to decode JSON plan.")
            return {"plan_steps": ["Default: Analyze ROAS"], "required_metrics": ["roas"]}
