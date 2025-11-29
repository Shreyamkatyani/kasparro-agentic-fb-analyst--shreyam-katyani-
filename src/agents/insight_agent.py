import json
from src.utils import logger, load_prompt

class InsightAgent:
    def __init__(self, llm):
        self.llm = llm
        self.prompt_template = load_prompt("insight_agent")

    def generate_insights(self, user_query, data_summary, plan, df):
        logger.info("Insight Agent: Generating hypotheses...")
        
        # Prepare specific data based on plan (simplified logic: group by key dimensions)
        # In a real system, this would dynamically query the DF based on 'plan'
        specific_data = ""
        
        # Helper to find column case-insensitively
        def get_col(name):
            return next((c for c in df.columns if c.lower() == name.lower()), None)

        audience_col = get_col('audience') or get_col('audience_type')
        creative_type_col = get_col('creative_type')
        spend_col = get_col('spend')
        revenue_col = get_col('revenue')
        roas_col = get_col('roas')
        ctr_col = get_col('ctr')

        if audience_col and spend_col and revenue_col and roas_col:
            specific_data += f"\nAudience Performance:\n{df.groupby(audience_col)[[spend_col, revenue_col, roas_col]].mean().to_string()}"
        
        if creative_type_col and ctr_col and roas_col:
            specific_data += f"\nCreative Performance:\n{df.groupby(creative_type_col)[[ctr_col, roas_col]].mean().to_string()}"

        prompt = self.prompt_template.format(
            user_query=user_query,
            data_summary=data_summary,
            plan=json.dumps(plan),
            specific_data=specific_data
        )
        
        response = self.llm.generate(prompt)
        try:
            insights = json.loads(response)
            logger.info(f"Generated {len(insights)} insights.")
            return insights
        except json.JSONDecodeError:
            logger.error("Insight Agent: Failed to decode JSON.")
            return []
