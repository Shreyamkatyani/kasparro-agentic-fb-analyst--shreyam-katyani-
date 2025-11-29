import pandas as pd
import json
from utils import LLMClient

class AnalystAgent:
    def __init__(self, llm_client):
        self.llm = llm_client

    def analyze_data(self, df, plan):
        """
        Performs data analysis based on the plan and generates insights.
        """
        # 1. Hard-coded Data Analysis (The "Tool" part of the agent)
        # Calculate core metrics if they don't exist
        if 'roas' not in df.columns and 'revenue' in df.columns and 'spend' in df.columns:
            df['roas'] = df['revenue'] / df['spend']
        
        if 'ctr' not in df.columns and 'clicks' in df.columns and 'impressions' in df.columns:
            df['ctr'] = (df['clicks'] / df['impressions']) * 100

        # Aggregations for context
        audience_performance = df.groupby('audience')[['spend', 'revenue', 'roas']].mean().to_dict()
        creative_performance = df.groupby('creative_type')[['ctr', 'roas']].mean().to_dict()
        
        # 2. LLM Interpretation (The "Cognitive" part of the agent)
        data_summary = f"""
        Audience Performance: {audience_performance}
        Creative Performance: {creative_performance}
        Total Spend: {df['spend'].sum()}
        Total Revenue: {df['revenue'].sum()}
        """
        
        prompt = f"""
        You are a Data Analyst.
        Here is the summarized performance data:
        {data_summary}
        
        Based on this, provide 3-5 key insights.
        Format as a JSON list of objects with keys: "insight", "evidence", "recommended_action".
        """
        
        response = self.llm.generate(prompt)
        try:
            insights = json.loads(response)
            return insights
        except json.JSONDecodeError:
            print("Error decoding Analyst LLM response.")
            return []
