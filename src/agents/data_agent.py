import pandas as pd
from src.utils import logger, load_prompt

class DataAgent:
    def __init__(self, llm, data_path):
        self.llm = llm
        self.data_path = data_path
        self.prompt_template = load_prompt("data_agent")

    def load_and_summarize(self):
        logger.info(f"Data Agent: Loading data from {self.data_path}...")
        try:
            df = pd.read_csv(self.data_path)
            
            # Calculate basic stats
            summary_stats = df.describe().to_string()
            columns = df.columns.tolist()
            total_rows = len(df)
            date_range = f"{df['date'].min()} to {df['date'].max()}" if 'date' in df.columns else "Unknown"

            # LLM Summary
            prompt = self.prompt_template.format(
                columns=columns,
                total_rows=total_rows,
                date_range=date_range
            )
            # We append the stats to the prompt context
            full_prompt = f"{prompt}\n\nData Statistics:\n{summary_stats}"
            
            summary_text = self.llm.generate(full_prompt)
            logger.info("Data Agent: Summary generated.")
            return df, summary_text
        except Exception as e:
            logger.error(f"Data Agent Error: {e}")
            return None, "Error loading data."
