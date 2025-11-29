from utils import LLMClient

class EvaluatorAgent:
    def __init__(self, llm_client):
        self.llm = llm_client

    def evaluate_and_report(self, insights, creatives):
        """
        Evaluates the quality of insights and creatives, and writes a final report.
        """
        context = f"""
        Insights: {insights}
        Creatives: {creatives}
        """
        
        prompt = f"""
        You are a Marketing Director.
        Review the following insights and creative proposals:
        {context}
        
        Write a professional markdown report summarizing the findings, evaluating the quality of the proposed creatives, and outlining next steps.
        """
        
        report = self.llm.generate(prompt)
        return report
