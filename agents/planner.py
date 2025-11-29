import json
from utils import LLMClient

class PlannerAgent:
    def __init__(self, llm_client):
        self.llm = llm_client

    def create_plan(self, data_columns):
        """
        Analyzes the available data columns and asks the LLM to generate an analysis plan.
        """
        prompt = f"""
        You are a Senior Media Buyer Planner.
        I have a dataset with the following columns: {data_columns}.
        
        Please create a step-by-step analysis plan to identify performance drivers.
        Return the response in JSON format with keys: "analysis_plan" (list of steps) and "metrics_to_compute" (list of metrics).
        """
        
        response = self.llm.generate(prompt)
        try:
            plan = json.loads(response)
            return plan
        except json.JSONDecodeError:
            print("Error decoding Planner LLM response.")
            return {
                "analysis_plan": ["Default: Analyze ROAS by AdSet"],
                "metrics_to_compute": ["ROAS", "Spend", "Revenue"]
            }
