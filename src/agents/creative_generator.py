import json
from src.utils import logger, load_prompt

class CreativeGeneratorAgent:
    def __init__(self, llm):
        self.llm = llm
        self.prompt_template = load_prompt("creative_generator")

    def generate(self, insights, df):
        logger.info("Creative Agent: Generating concepts...")
        
        # Find top creatives to use as examples
        top_creatives = ""
        # Check for ROAS column (case insensitive)
        roas_col = next((col for col in df.columns if col.lower() == 'roas'), None)
        
        # Check for creative copy column
        copy_col = next((col for col in df.columns if col.lower() in ['creative_copy', 'creative_message', 'ad_copy']), None)

        if copy_col and roas_col:
            top_df = df.sort_values(roas_col, ascending=False).head(3)
            # Ensure creative_hook exists, otherwise just use copy
            cols_to_show = [copy_col, roas_col]
            if 'creative_hook' in df.columns:
                cols_to_show.insert(0, 'creative_hook')
            
            top_creatives = top_df[cols_to_show].to_string()

        prompt = self.prompt_template.format(
            insights=json.dumps(insights),
            top_creatives=top_creatives
        )
        
        response = self.llm.generate(prompt)
        try:
            creatives = json.loads(response)
            return creatives
        except json.JSONDecodeError:
            logger.error("Creative Agent: Failed to decode JSON.")
            return {}
