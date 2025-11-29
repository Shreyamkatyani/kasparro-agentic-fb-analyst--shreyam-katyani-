from src.utils import logger, load_prompt

class EvaluatorAgent:
    def __init__(self, llm):
        self.llm = llm
        self.prompt_template = load_prompt("evaluator")

    def evaluate(self, insights, creatives):
        logger.info("Evaluator Agent: Validating and reporting...")
        
        prompt = self.prompt_template.format(
            insights=insights,
            creatives=creatives
        )
        
        report = self.llm.generate(prompt)
        return report
