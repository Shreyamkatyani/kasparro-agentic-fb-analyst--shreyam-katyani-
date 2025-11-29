import json
from utils import LLMClient

class CreativeGeneratorAgent:
    def __init__(self, llm_client):
        self.llm = llm_client

    def generate_creatives(self, insights):
        """
        Generates new creative concepts based on the provided insights.
        """
        insights_str = json.dumps(insights)
        
        prompt = f"""
        You are a Creative Strategist.
        Here are the latest performance insights:
        {insights_str}
        
        Please generate new ad creative concepts (Hooks, Copy, CTA) that align with these insights.
        Return a JSON object with keys "static_creatives" and "video_creatives".
        """
        
        response = self.llm.generate(prompt)
        try:
            creatives = json.loads(response)
            return creatives
        except json.JSONDecodeError:
            print("Error decoding Creative Generator LLM response.")
            return {}
